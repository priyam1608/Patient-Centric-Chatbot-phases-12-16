import json
import uuid
from datetime import datetime
from typing import Dict, Any, Optional, List
from .enums import Phase
from .logging import get_logger

logger = get_logger()

class WorkflowState:
    """Mutable workflow state that persists across care planning phases."""
    
    def __init__(self, state_id: Optional[str] = None, patient_data: Optional[Dict[str, Any]] = None):
        self.state_id = state_id or str(uuid.uuid4())
        self.current_phase = Phase.DIAGNOSTIC_SYNTHESIS
        self.completed_phases = []
        
        # Patient profile from prior intake phases
        self.patient_profile = {
            "patient_id": patient_data.get("patient_id", "MP001") if patient_data else "MP001",
            "name": patient_data.get("name", "Mogli Patel") if patient_data else "Mogli Patel",
            "age": patient_data.get("age", 62) if patient_data else 62,
            "gender": patient_data.get("gender", "M") if patient_data else "M",
            "mrn": patient_data.get("mrn", "MP001") if patient_data else "MP001"
        }
        
        # Clinical data from prior diagnostic phases
        self.clinical_data = patient_data.get("clinical_data", {}) if patient_data else {}
        
        # Phase outputs
        self.phase_outputs = {
            Phase.DIAGNOSTIC_SYNTHESIS.value: {},
            Phase.RISK_STRATIFICATION.value: {},
            Phase.CLINICAL_DECISION_SUPPORT.value: {},
            Phase.CARE_TEAM_ASSEMBLY.value: {},
            Phase.CARE_PLAN_CREATION.value: {}
        }
        
        self.chat_history = []
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert state to dictionary for storage."""
        return {
            "state_id": self.state_id,
            "current_phase": self.current_phase.value if isinstance(self.current_phase, Phase) else self.current_phase,
            "completed_phases": [p.value if isinstance(p, Phase) else p for p in self.completed_phases],
            "patient_profile": self.patient_profile,
            "clinical_data": self.clinical_data,
            "phase_outputs": self.phase_outputs,
            "chat_history": self.chat_history,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'WorkflowState':
        """Create state from dictionary."""
        state = cls(state_id=data.get("state_id"))
        state.current_phase = Phase(data.get("current_phase", Phase.DIAGNOSTIC_SYNTHESIS.value))
        state.completed_phases = [Phase(p) for p in data.get("completed_phases", [])]
        state.patient_profile = data.get("patient_profile", state.patient_profile)
        state.clinical_data = data.get("clinical_data", {})
        state.phase_outputs = data.get("phase_outputs", state.phase_outputs)
        state.chat_history = data.get("chat_history", [])
        state.created_at = data.get("created_at", state.created_at)
        state.updated_at = data.get("updated_at", state.updated_at)
        return state
    
    def update_timestamp(self):
        """Update the last modified timestamp."""
        self.updated_at = datetime.now().isoformat()
    
    def add_chat_message(self, role: str, content: str, phase: str):
        """Add a chat message to the history."""
        self.chat_history.append({
            "role": role,
            "content": content,
            "phase": phase,
            "timestamp": datetime.now().isoformat()
        })
        self.update_timestamp()
    
    def get_phase_chat_history(self, phase: str) -> List[Dict[str, Any]]:
        """Get chat history filtered by phase."""
        return [msg for msg in self.chat_history if msg.get("phase") == phase]
    
    def mark_phase_completed(self, phase: Phase):
        """Mark a phase as completed."""
        if phase not in self.completed_phases:
            self.completed_phases.append(phase)
            self.update_timestamp()
            logger.info(f"Phase {phase.value} completed.")
    
    def advance_to_next_phase(self):
        """Advance to the next phase."""
        next_phase = Phase.get_next_phase(self.current_phase)
        if next_phase:
            self.current_phase = next_phase
            self.update_timestamp()
            logger.info(f"Advanced to phase {self.current_phase.value}")
        else:
            self.current_phase = Phase.COMPLETED
            logger.info("Workflow completed.")
    
    def update_phase_output(self, phase: Phase, output: Dict[str, Any]):
        """Update the structured output for a specific phase."""
        phase_key = phase.value if isinstance(phase, Phase) else phase
        self.phase_outputs[phase_key] = output
        self.update_timestamp()
