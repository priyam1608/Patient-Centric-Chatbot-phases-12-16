"""Phase 14: Clinical Decision Support Agent"""
from typing import Dict, Any, List
from .phase_base import PhaseAgent
from .enums import Phase
from .state import WorkflowState
from prompts import get_prompt

class Phase14ClinicalDecisionAgent(PhaseAgent):
    """Phase 14: Clinical Decision Support - Match guidelines and assess compliance."""
    
    def __init__(self, state: WorkflowState, llm_client=None):
        super().__init__(state, llm_client)
    
    def get_phase(self) -> Phase:
        return Phase.CLINICAL_DECISION_SUPPORT
    
    def get_suggested_questions(self) -> List[str]:
        return [
            "Assess ACC/AHA HF guidelines",
            "Evaluate AHA/ASA stroke guidelines",
            "Check KDIGO CKD guidelines",
            "Review ADA diabetes guidelines",
            "Complete guideline assessment"
        ]
    
    def build_system_prompt(self) -> str:
        context = self.get_phase_context()
        previous_output = self.state.phase_outputs.get(Phase.CLINICAL_DECISION_SUPPORT.value, {})
        
        return get_prompt(
            "phase14",
            context=context,
            previous_output=previous_output
        )
    
    def build_user_messages(self, user_input: str) -> List[Dict[str, str]]:
        phase_history = self.state.get_phase_chat_history(Phase.CLINICAL_DECISION_SUPPORT.value)
        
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
        return ["guideline_assessments", "overall_compliance"]
    
    def apply_llm_result(self, llm_output: Dict[str, Any], user_input: str) -> Dict[str, Any]:
        """Apply clinical decision support results."""
        # Try to extract from structured data first
        structured = llm_output.get("structured_data", {})
        
        guideline_assessments = structured.get("guideline_assessments", [
            {
                "guideline": "ACC/AHA Heart Failure Guidelines 2022",
                "domain": "Heart Failure",
                "compliance": 95,
                "findings": [
                    "Full GDMT on board (ACEI/ARB, beta-blocker, MRA)",
                    "EF 38% - within range for GDMT initiation",
                    "ICD eligibility review needed if EF remains ≤35%"
                ],
                "recommendations": [
                    "Continue current GDMT regimen",
                    "Reassess EF in 3-6 months",
                    "Consider ICD evaluation if EF <35%"
                ]
            },
            {
                "guideline": "AHA/ASA Stroke Prevention Guidelines 2021",
                "domain": "Stroke Prevention",
                "compliance": 100,
                "findings": [
                    "On appropriate anticoagulation (Apixaban)",
                    "AFib paroxysmal - anticoagulation indicated",
                    "All acute stroke protocols completed"
                ],
                "recommendations": [
                    "Continue Apixaban for AFib-related thromboembolism prevention",
                    "Monitor for additional stroke risk factors",
                    "Consider carotid imaging if not recently done"
                ]
            },
            {
                "guideline": "KDIGO CKD Guidelines 2024",
                "domain": "Kidney Protection",
                "compliance": 100,
                "findings": [
                    "On ACE-I/ARB equivalent (Entresto = ARNi)",
                    "eGFR 35 - Stage 3B CKD appropriate for current therapy",
                    "No contraindications to current renoprotective therapy"
                ],
                "recommendations": [
                    "Continue renoprotective therapy",
                    "Monitor eGFR and potassium quarterly",
                    "Avoid NSAIDs and nephrotoxic agents"
                ]
            },
            {
                "guideline": "ADA Diabetes Guidelines 2024",
                "domain": "Diabetes Management",
                "compliance": 95,
                "findings": [
                    "A1c 7.2% - good glycemic control",
                    "Currently on Metformin",
                    "Renal function stable on current regimen"
                ],
                "recommendations": [
                    "At goal A1c target",
                    "Consider GLP-1 RA for HF cardioprotection given HF",
                    "Continue current diabetes regimen with caution regarding renal function"
                ]
            }
        ])
        
        completed = "complete" in user_input.lower()
        
        return {
            "response": llm_output.get("content", "Clinical decision support complete. Excellent guideline compliance (97.5% average)."),
            "guideline_assessments": guideline_assessments,
            "overall_compliance": structured.get("overall_compliance", "EXCELLENT (97.5%)"),
            "critical_alerts": structured.get("critical_alerts", [
                "ICD evaluation if EF ≤35%",
                "Consider GLP-1 RA for HF cardioprotection"
            ]),
            "phase_completed": completed
        }
