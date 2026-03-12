"""Data models for clinical findings and outputs."""
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from datetime import datetime

@dataclass
class DiagnosticFinding:
    """Model for diagnostic findings."""
    primary_diagnosis: str
    differential_diagnoses: List[str] = field(default_factory=list)
    affected_systems: List[str] = field(default_factory=list)
    disease_interactions: List[str] = field(default_factory=list)
    confidence_score: int = 0
    complexity_score: int = 0
    complexity_category: str = "moderate"

@dataclass
class RiskModel:
    """Model for individual risk assessment."""
    model_name: str
    risk_type: str
    score: int
    category: str
    alert: str
    recommendation: str

@dataclass
class GuidelineAssessment:
    """Model for clinical guideline assessment."""
    guideline_name: str
    domain: str
    compliance_percentage: int
    key_findings: List[str]
    recommendations: List[str]

@dataclass
class TeamMember:
    """Model for care team member."""
    name: str
    title: str
    specialty: str
    role_in_care: str
    contact: Optional[str] = None

@dataclass
class CarePlan:
    """Model for a patient care plan."""
    patient_id: str
    plan_date: str
    problems: List[Dict[str, Any]] = field(default_factory=list)
    goals: List[str] = field(default_factory=list)
    interventions: List[str] = field(default_factory=list)
    monitoring_plan: List[str] = field(default_factory=list)
    education_topics: List[str] = field(default_factory=list)
    follow_up_schedule: Dict[str, str] = field(default_factory=dict)
