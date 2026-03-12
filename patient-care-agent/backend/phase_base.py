from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from .state import WorkflowState
from .enums import Phase
from .logging import get_logger
from llm import LLMClient

logger = get_logger()

class PhaseAgent(ABC):
    """Base class for all care planning phase agents."""
    
    def __init__(self, state: WorkflowState, llm_client: Optional[Any] = None):
        self.state = state
        self.llm_client = llm_client or LLMClient()
        self.phase = self.get_phase()
        self.logger = logger
        
    @abstractmethod
    def get_phase(self) -> Phase:
        """Return the phase this agent handles."""
        pass
    
    @abstractmethod
    def get_suggested_questions(self) -> List[str]:
        """Return a list of suggested questions for this phase."""
        pass
    
    @abstractmethod
    def build_system_prompt(self) -> str:
        """Build the system prompt for this phase based on current state."""
        pass
    
    @abstractmethod
    def build_user_messages(self, user_input: str) -> List[Dict[str, str]]:
        """Build the user messages for the LLM based on input and history."""
        pass
    
    @abstractmethod
    def apply_llm_result(self, llm_output: Dict[str, Any], user_input: str) -> Dict[str, Any]:
        """Apply the structured LLM result to the state and return phase output."""
        pass
    
    def get_phase_context(self) -> Dict[str, Any]:
        """Get context about the current phase and completed phases."""
        return {
            "current_phase": self.phase.value,
            "completed_phases": [p.value for p in self.state.completed_phases],
            "phase_index": Phase.get_phase_index(self.phase),
            "patient_profile": self.state.patient_profile,
            "clinical_data": self.state.clinical_data,
            "previous_outputs": {
                phase: self.state.phase_outputs.get(phase, {})
                for phase in self.state.completed_phases
            }
        }
    
    def process_input(self, user_input: str) -> Dict[str, Any]:
        """Process user input through the LLM and update state."""
        try:
            # Add user message to history
            self.state.add_chat_message("user", user_input, self.phase.value)
            
            # Build messages for LLM
            system_prompt = self.build_system_prompt()
            user_messages = self.build_user_messages(user_input)
            
            # Call LLM
            llm_response = self.llm_client.chat_completion(
                system_prompt=system_prompt,
                messages=user_messages
            )
            
            # Add assistant response to history
            assistant_content = llm_response.get("content", "")
            self.state.add_chat_message("assistant", assistant_content, self.phase.value)
            
            # Apply structured results
            phase_output = self.apply_llm_result(llm_response, user_input)
            
            # Check if phase should be marked as completed
            if self.should_complete_phase(phase_output):
                self.state.mark_phase_completed(self.phase)
                self.logger.info(f"Phase {self.phase.value} completed automatically")
            
            # Update state
            self.state.update_phase_output(self.phase, phase_output)
            
            return {
                "response": assistant_content,
                "phase_output": phase_output,
                "phase_completed": self.phase in self.state.completed_phases,
                "next_phase": self.state.current_phase.value
            }
            
        except Exception as e:
            self.logger.error(f"Error processing input in phase {self.phase.value}: {str(e)}")
            return {
                "response": "I encountered an error processing your request. Please try again.",
                "phase_output": {},
                "phase_completed": False,
                "next_phase": self.phase.value
            }
    
    def should_complete_phase(self, phase_output: Dict[str, Any]) -> bool:
        """Determine if the phase should be marked as completed based on output."""
        # require explicit completion signal from LLM/user
        if not phase_output.get("phase_completed"):
            return False
        # also ensure required fields are populated if any
        required_fields = self.get_required_fields()
        if not required_fields:
            return True
        return all(phase_output.get(field) for field in required_fields)
    
    @abstractmethod
    def get_required_fields(self) -> List[str]:
        """Return list of required fields that must be populated to complete phase."""
        pass
