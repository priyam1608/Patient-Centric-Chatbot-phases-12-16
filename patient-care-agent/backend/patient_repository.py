"""Patient repository for data access."""
import json
from pathlib import Path
from typing import Optional, Dict, Any
from .logging import get_logger

logger = get_logger()

class PatientRepository:
    """Repository for accessing patient data and clinical information."""
    
    def __init__(self, data_file: Optional[str] = None):
        if data_file is None:
            data_file = Path(__file__).parent.parent.parent / "patient.json"
        
        self.data_file = Path(data_file)
        self.patient_data = self._load_patient_data()
    
    def _load_patient_data(self) -> Dict[str, Any]:
        """Load patient data from file."""
        try:
            if self.data_file.exists():
                with open(self.data_file, "r") as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Error loading patient data: {str(e)}")
        
        return {}
    
    def get_patient(self, patient_id: str) -> Optional[Dict[str, Any]]:
        """Get patient data by ID."""
        if self.patient_data.get("patient_id") == patient_id:
            return self.patient_data
        return None
    
    def get_lab_results(self) -> Dict[str, Any]:
        """Get lab results for the patient."""
        return self.patient_data.get("lab_results", {})
    
    def get_imaging_studies(self) -> Dict[str, Any]:
        """Get imaging studies for the patient."""
        return self.patient_data.get("imaging_studies", {})
    
    def get_medications(self) -> list:
        """Get medications for the patient."""
        return self.patient_data.get("medications", [])
    
    def get_vital_signs(self) -> Dict[str, Any]:
        """Get vital signs for the patient."""
        return self.patient_data.get("vital_signs", {})
