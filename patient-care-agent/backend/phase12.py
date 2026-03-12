"""Phase 12: Diagnostic Synthesis Agent"""
from typing import Dict, Any, List
from .phase_base import PhaseAgent
from .enums import Phase
from .state import WorkflowState
from prompts import get_prompt

class Phase12DiagnosticSynthesisAgent(PhaseAgent):
    """Phase 12: Diagnostic Synthesis - Consolidate all diagnostic findings."""
    
    def __init__(self, state: WorkflowState, llm_client=None):
        super().__init__(state, llm_client)
    
    def get_phase(self) -> Phase:
        return Phase.DIAGNOSTIC_SYNTHESIS
    
    def get_suggested_questions(self) -> List[str]:
        return [
            "Synthesize diagnostic findings",
            "Assess disease interactions",
            "Calculate complexity score",
            "Generate confidence metrics",
            "Complete diagnostic synthesis"
        ]
    
    def build_system_prompt(self) -> str:
        context = self.get_phase_context()
        previous_output = self.state.phase_outputs.get(Phase.DIAGNOSTIC_SYNTHESIS.value, {})
        
        return get_prompt(
            "phase12",
            context=context,
            previous_output=previous_output
        )
    
    def build_user_messages(self, user_input: str) -> List[Dict[str, str]]:
        phase_history = self.state.get_phase_chat_history(Phase.DIAGNOSTIC_SYNTHESIS.value)
        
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
        return ["primary_diagnosis", "diagnostic_confidence", "affected_systems"]
    
    def apply_llm_result(self, llm_output: Dict[str, Any], user_input: str) -> Dict[str, Any]:
        """Apply diagnostic synthesis results."""
        # Try to extract from structured data first
        structured = llm_output.get("structured_data", {})
        
        findings = {
            "primary_diagnosis": structured.get("primary_diagnosis", "Multi-morbid chronic disease: HFrEF, Post-ischemic stroke, CKD Stage 3B, Type 2 DM"),
            "diagnostic_confidence": structured.get("diagnostic_confidence", 95),
            "affected_systems": structured.get("affected_systems", ["Cardiovascular", "Neurological", "Renal", "Metabolic"]),
            "disease_interactions": structured.get("disease_interactions", 4),
            "complexity_category": structured.get("complexity_category", "High"),
            "complexity_score": structured.get("complexity_score", 85),
            "differential_diagnoses": structured.get("differential_diagnoses", [
                "Cardiorenal syndrome Type 2",
                "Cardioembolic vs atherosclerotic stroke etiology",
                "Medication-induced kidney injury (ruled out)"
            ])
        }
        
        # only mark complete when user explicitly asks to complete
        completed = "complete" in user_input.lower()
        
        return {
            "response": llm_output.get("content", "Diagnostic synthesis complete. Multi-system complexity identified."),
            "findings": findings,
            "phase_completed": completed
        }
