"""Phase 16: Care Plan Creation Agent"""
from typing import Dict, Any, List
from .phase_base import PhaseAgent
from .enums import Phase
from .state import WorkflowState
from prompts import get_prompt
from datetime import datetime

class Phase16CarePlanAgent(PhaseAgent):
    """Phase 16: Care Plan Creation - Document comprehensive care plan."""
    
    def __init__(self, state: WorkflowState, llm_client=None):
        super().__init__(state, llm_client)
    
    def get_phase(self) -> Phase:
        return Phase.CARE_PLAN_CREATION
    
    def get_suggested_questions(self) -> List[str]:
        return [
            "Generate HF care goals",
            "Define stroke recovery plan",
            "Establish CKD monitoring",
            "Set diabetes targets",
            "Create follow-up schedule"
        ]
    
    def build_system_prompt(self) -> str:
        context = self.get_phase_context()
        previous_output = self.state.phase_outputs.get(Phase.CARE_PLAN_CREATION.value, {})
        
        return get_prompt(
            "phase16",
            context=context,
            previous_output=previous_output
        )
    
    def build_user_messages(self, user_input: str) -> List[Dict[str, str]]:
        phase_history = self.state.get_phase_chat_history(Phase.CARE_PLAN_CREATION.value)
        
        messages = []
        for msg in phase_history[-6:]:
            if msg["content"] != user_input:
                messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
        
        messages.append({
            "role": "user",
            "content": user_input
        })
        
        return messages
    
    def get_required_fields(self) -> List[str]:
        return ["care_plan", "plan_summary"]
    
    def apply_llm_result(self, llm_output: Dict[str, Any], user_input: str) -> Dict[str, Any]:
        """Apply care plan creation results."""
        # Try to extract structured output if available
        structured = llm_output.get("structured_data", {})

        care_plan = structured.get("care_plan", {
            "patient_id": "MP001",
            "patient_name": "Mogli Patel",
            "plan_date": datetime.now().strftime("%Y-%m-%d"),
            "care_team_lead": "Dr. Sarah Chen, MD",
            "problems": []
        })

        plan_summary = structured.get(
            "plan_summary",
            llm_output.get("content", "Care plan generated.")
        )

        # explicit completion flag from user message
        completed = "complete" in user_input.lower()

        return {
            "response": llm_output.get("content", "Care plan generated."),
            "care_plan": care_plan,
            "plan_summary": plan_summary,
            "phase_completed": completed
        }

