from enum import Enum

class Phase(Enum):
    """Enumeration of all diagnostic and care planning phases."""
    DIAGNOSTIC_SYNTHESIS = "phase12"
    RISK_STRATIFICATION = "phase13"
    CLINICAL_DECISION_SUPPORT = "phase14"
    CARE_TEAM_ASSEMBLY = "phase15"
    CARE_PLAN_CREATION = "phase16"
    COMPLETED = "completed"
    
    @classmethod
    def get_next_phase(cls, current_phase):
        """Get the next phase in the workflow."""
        phases = [cls.DIAGNOSTIC_SYNTHESIS, cls.RISK_STRATIFICATION, 
                 cls.CLINICAL_DECISION_SUPPORT, cls.CARE_TEAM_ASSEMBLY,
                 cls.CARE_PLAN_CREATION, cls.COMPLETED]
        try:
            current_index = phases.index(current_phase)
            return phases[current_index + 1] if current_index + 1 < len(phases) else cls.COMPLETED
        except (ValueError, IndexError):
            return cls.COMPLETED

    @classmethod
    def get_phase_index(cls, phase):
        """Get the numeric index of a phase."""
        phase_order = {
            cls.DIAGNOSTIC_SYNTHESIS: 0,
            cls.RISK_STRATIFICATION: 1,
            cls.CLINICAL_DECISION_SUPPORT: 2,
            cls.CARE_TEAM_ASSEMBLY: 3,
            cls.CARE_PLAN_CREATION: 4,
            cls.COMPLETED: 5
        }
        return phase_order.get(phase, -1)


class RiskLevel(Enum):
    """Enum for risk severity levels."""
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    CRITICAL = "critical"


class ComplexityCategory(Enum):
    """Enum for complexity categories."""
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
