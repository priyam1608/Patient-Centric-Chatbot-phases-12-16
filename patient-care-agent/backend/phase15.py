"""Phase 15: Care Team Assembly Agent"""
from typing import Dict, Any, List
from .phase_base import PhaseAgent
from .enums import Phase
from .state import WorkflowState
from prompts import get_prompt

class Phase15CareTeamAgent(PhaseAgent):
    """Phase 15: Care Team Assembly - Build optimal multidisciplinary team."""
    
    def __init__(self, state: WorkflowState, llm_client=None):
        super().__init__(state, llm_client)
    
    def get_phase(self) -> Phase:
        return Phase.CARE_TEAM_ASSEMBLY
    
    def get_suggested_questions(self) -> List[str]:
        return [
            "Recommend care team members",
            "Identify team lead",
            "Define roles and responsibilities",
            "Estimate care costs",
            "Complete team assembly"
        ]
    
    def build_system_prompt(self) -> str:
        context = self.get_phase_context()
        previous_output = self.state.phase_outputs.get(Phase.CARE_TEAM_ASSEMBLY.value, {})
        
        return get_prompt(
            "phase15",
            context=context,
            previous_output=previous_output
        )
    
    def build_user_messages(self, user_input: str) -> List[Dict[str, str]]:
        phase_history = self.state.get_phase_chat_history(Phase.CARE_TEAM_ASSEMBLY.value)
        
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
        return ["care_team", "team_lead"]
    
    def apply_llm_result(self, llm_output: Dict[str, Any], user_input: str) -> Dict[str, Any]:
        """Apply care team assembly results."""
        # Try to extract from structured data first
        structured = llm_output.get("structured_data", {})
        
        care_team = structured.get("care_team", [
            {
                "name": "Dr. Sarah Chen, MD",
                "title": "Cardiologist",
                "specialty": "Heart Failure",
                "role_in_care": "Team Lead - HF Management & Coordination",
                "contact": "(555) 123-4567"
            },
            {
                "name": "Dr. James Martinez, MD",
                "title": "Nephrologist",
                "specialty": "Nephrology",
                "role_in_care": "CKD Management & Renal Function Monitoring",
                "contact": "(555) 234-5678"
            },
            {
                "name": "Dr. Lisa Wong, MD",
                "title": "Neurologist",
                "specialty": "Neurology/Stroke",
                "role_in_care": "Stroke Recovery & Rehabilitation Planning",
                "contact": "(555) 345-6789"
            },
            {
                "name": "Dr. Michael Kumar, MD",
                "title": "Endocrinologist",
                "specialty": "Diabetes & Metabolism",
                "role_in_care": "Diabetes Optimization & Metabolic Control",
                "contact": "(555) 456-7890"
            },
            {
                "name": "Dr. Jennifer Lee, MD",
                "title": "Primary Care Physician",
                "specialty": "Internal Medicine",
                "role_in_care": "Overall Patient Coordination & Preventive Care",
                "contact": "(555) 567-8901"
            },
            {
                "name": "Patricia Johnson, RN",
                "title": "Nurse Navigator",
                "specialty": "Care Coordination",
                "role_in_care": "Patient Advocacy & Education Coordination",
                "contact": "(555) 678-9012"
            },
            {
                "name": "David Rodriguez, RN",
                "title": "Care Coordinator",
                "specialty": "Case Management",
                "role_in_care": "Appointment Scheduling & System Navigation",
                "contact": "(555) 789-0123"
            },
            {
                "name": "Rachel Thompson, RD",
                "title": "Registered Dietitian",
                "specialty": "Medical Nutrition Therapy",
                "role_in_care": "Dietary Counseling (heart-healthy, renal diet)",
                "contact": "(555) 890-1234"
            },
            {
                "name": "Tom Anderson, PT",
                "title": "Physical Therapist",
                "specialty": "Rehabilitation",
                "role_in_care": "Fall Prevention & Mobility Enhancement",
                "contact": "(555) 901-2345"
            },
            {
                "name": "Susan Williams, PharmD",
                "title": "Clinical Pharmacist",
                "specialty": "Medication Management",
                "role_in_care": "Drug Interaction Review & Dosage Optimization",
                "contact": "(555) 012-3456"
            },
            {
                "name": "Margaret Smith, LCSW",
                "title": "Social Worker",
                "specialty": "Psychosocial Support",
                "role_in_care": "Mental Health & Social Resource Navigation",
                "contact": "(555) 123-4568"
            }
        ])
        
        # compute explicit completion flag based on input
        completed = "complete" in user_input.lower()
        
        return {
            "response": llm_output.get("content", "Care team assembled. 11-member multidisciplinary team with Dr. Chen as lead."),
            "care_team": care_team,
            "team_size": structured.get("team_size", 11),
            "team_lead": structured.get("team_lead", "Dr. Sarah Chen, MD (Cardiologist)"),
            "estimated_monthly_cost": structured.get("estimated_monthly_cost", "$8,600"),
            "coordination_plan": structured.get("coordination_plan", "Weekly coordinator meetings, monthly full team reviews, shared EHR access"),
            "phase_completed": completed
        }
