"""Persistent storage for patient workflow states."""
import json
import os
from pathlib import Path
from typing import List, Dict, Any, Optional
from backend.state import WorkflowState
from backend.logging import get_logger

logger = get_logger()

class StateStorage:
    """In-memory and file-based storage for workflow states."""
    
    def __init__(self, storage_dir: Optional[str] = None):
        self.storage_dir = Path(storage_dir) if storage_dir else Path(__file__).parent.parent / "data"
        self.storage_dir.mkdir(exist_ok=True)
        self.states: Dict[str, WorkflowState] = {}
        self._load_all_states()
    
    def save_state(self, state: WorkflowState) -> bool:
        """Save a state to storage."""
        try:
            self.states[state.state_id] = state
            
            # Save to file
            state_file = self.storage_dir / f"{state.state_id}.json"
            with open(state_file, "w") as f:
                json.dump(state.to_dict(), f, indent=2)
            
            logger.info(f"State {state.state_id} saved")
            return True
        except Exception as e:
            logger.error(f"Error saving state: {str(e)}")
            return False
    
    def get_state(self, state_id: str) -> Optional[WorkflowState]:
        """Get a state by ID."""
        return self.states.get(state_id)
    
    def delete_session(self, state_id: str) -> bool:
        """Delete a session."""
        try:
            if state_id in self.states:
                del self.states[state_id]
            
            state_file = self.storage_dir / f"{state_id}.json"
            if state_file.exists():
                state_file.unlink()
            
            logger.info(f"Session {state_id} deleted")
            return True
        except Exception as e:
            logger.error(f"Error deleting session: {str(e)}")
            return False
    
    def list_active_sessions(self) -> List[Dict[str, Any]]:
        """List all active sessions."""
        return [
            {
                "state_id": state_id,
                "current_phase": state.current_phase.value,
                "patient_name": state.patient_profile.get("name", "Unknown")
            }
            for state_id, state in self.states.items()
        ]
    
    def _load_all_states(self):
        """Load all states from storage directory."""
        try:
            for state_file in self.storage_dir.glob("*.json"):
                with open(state_file, "r") as f:
                    state_data = json.load(f)
                    state = WorkflowState.from_dict(state_data)
                    self.states[state.state_id] = state
        except Exception as e:
            logger.error(f"Error loading states: {str(e)}")
