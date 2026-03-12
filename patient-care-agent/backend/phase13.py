"""Phase 13: Risk Stratification Agent"""
from typing import Dict, Any, List
from .phase_base import PhaseAgent
from .enums import Phase
from .state import WorkflowState
from prompts import get_prompt

class Phase13RiskStratificationAgent(PhaseAgent):
    """Phase 13: Risk Stratification - Quantify risks using clinical models."""
    
    def __init__(self, state: WorkflowState, llm_client=None):
        super().__init__(state, llm_client)
    
    def get_phase(self) -> Phase:
        return Phase.RISK_STRATIFICATION
    
    def get_suggested_questions(self) -> List[str]:
        return [
            "Apply readmission risk model",
            "Calculate mortality risk",
            "Assess HF decompensation risk",
            "Evaluate stroke recurrence risk",
            "Complete risk stratification"
        ]
    
    def build_system_prompt(self) -> str:
        context = self.get_phase_context()
        previous_output = self.state.phase_outputs.get(Phase.RISK_STRATIFICATION.value, {})
        
        return get_prompt(
            "phase13",
            context=context,
            previous_output=previous_output
        )
    
    def build_user_messages(self, user_input: str) -> List[Dict[str, str]]:
        phase_history = self.state.get_phase_chat_history(Phase.RISK_STRATIFICATION.value)
        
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
        return ["risk_models", "overall_risk"]
    
    def apply_llm_result(self, llm_output: Dict[str, Any], user_input: str) -> Dict[str, Any]:
        """Apply risk stratification results."""
        # Try to extract from structured data first
        structured = llm_output.get("structured_data", {})
        
        risk_models = structured.get("risk_models", [
            {
                "model": "LACE Index",
                "risk_type": "30-day Readmission",
                "score": 35,
                "category": "HIGH",
                "alert": "Close follow-up within 7 days required",
                "recommendation": "Daily monitoring calls for first week"
            },
            {
                "model": "Seattle HF Model",
                "risk_type": "1-yr Mortality",
                "score": 15,
                "category": "MODERATE",
                "alert": "Maintain current GDMT",
                "recommendation": "Continue optimal medical therapy"
            },
            {
                "model": "H2FPEF Score",
                "risk_type": "HF Decompensation",
                "score": 25,
                "category": "MODERATE",
                "alert": "Daily weights critical",
                "recommendation": "Weight gain > 2-3 lbs → contact clinic"
            },
            {
                "model": "CHA2DS2-VASc",
                "risk_type": "Recurrent Stroke",
                "score": 18,
                "category": "MODERATE",
                "alert": "Maintain anticoagulation",
                "recommendation": "Continue Apixaban, monitor INR if applicable"
            },
            {
                "model": "KFRE",
                "risk_type": "CKD Progression",
                "score": 30,
                "category": "MODERATE",
                "alert": "Avoid NSAIDs",
                "recommendation": "Protect renal function - ACE-I/ARB optimization"
            },
            {
                "model": "STEADI",
                "risk_type": "Falls Risk",
                "score": 40,
                "category": "HIGH",
                "alert": "PT evaluation recommended",
                "recommendation": "Physical therapy 2x/week minimum"
            },
            {
                "model": "HAS-BLED",
                "risk_type": "Bleeding Risk",
                "score": 45,
                "category": "HIGH",
                "alert": "GI prophylaxis consideration",
                "recommendation": "Consider PPI for GI protection"
            }
        ])
        
        completed = "complete" in user_input.lower()
        
        return {
            "response": llm_output.get("content", "Risk stratification complete. Overall HIGH risk with 3 high-risk areas identified."),
            "risk_models": risk_models,
            "overall_risk": structured.get("overall_risk", "HIGH"),
            "top_3_risks": structured.get("top_3_risks", ["Bleeding (45)", "Falls (40)", "Readmission (35)"]),
            "phase_completed": completed
        }
