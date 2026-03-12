"""Shared UI components for all phases."""
import streamlit as st
import sys
import os
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from backend.state import WorkflowState
from backend.enums import Phase
from storage import StateStorage
from backend.patient_repository import PatientRepository

def initialize_session_state():
    """Initialize Streamlit session state."""
    if "storage" not in st.session_state:
        st.session_state.storage = StateStorage()
    
    if "current_state" not in st.session_state:
        st.session_state.current_state = None
    
    if "current_session_id" not in st.session_state:
        st.session_state.current_session_id = None

def load_or_create_session() -> WorkflowState:
    """Load existing session or create new one."""
    patient_repo = PatientRepository()
    patient_data = patient_repo.get_patient("MP001")
    
    state = WorkflowState(patient_data=patient_data)
    st.session_state.storage.save_state(state)
    st.session_state.current_session_id = state.state_id
    
    return state

def display_phase_header(state: WorkflowState):
    """Display phase header with progress bar."""
    phase_index = Phase.get_phase_index(state.current_phase)
    total_phases = 5
    
    # Current phase display
    phase_names = {
        Phase.DIAGNOSTIC_SYNTHESIS: "📋 Phase 12: Diagnostic Synthesis",
        Phase.RISK_STRATIFICATION: "📊 Phase 13: Risk Stratification", 
        Phase.CLINICAL_DECISION_SUPPORT: "📖 Phase 14: Clinical Decision Support",
        Phase.CARE_TEAM_ASSEMBLY: "👥 Phase 15: Care Team Assembly",
        Phase.CARE_PLAN_CREATION: "🎯 Phase 16: Care Plan Creation",
        Phase.COMPLETED: "✅ Workflow Completed"
    }
    
    current_name = phase_names.get(state.current_phase, "Unknown Phase")
    
    st.markdown(f"## {current_name}")
    st.markdown(f"**Patient:** {state.patient_profile.get('name', 'Unknown')} (ID: {state.patient_profile.get('patient_id', 'Unknown')})")
    
    # Progress bar
    progress = (len(state.completed_phases) / total_phases) * 100
    st.progress(progress / 100)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Current Phase", f"{phase_index + 1}/{total_phases}")
    with col2:
        st.metric("Completed", f"{len(state.completed_phases)}/{total_phases}")
    with col3:
        if state.current_phase != Phase.COMPLETED:
            st.metric("Next Phase", phase_index + 2 if phase_index + 1 < total_phases else "Complete")
    
    st.markdown("---")
    st.metric("Completed Phases", len(state.completed_phases))
    with col3:
        st.metric("Remaining Phases", total_phases - len(state.completed_phases))

def display_patient_summary(state: WorkflowState):
    """Display patient summary information."""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.write("**Patient ID:**")
        st.write(state.patient_profile.get("patient_id", "N/A"))
    
    with col2:
        st.write("**Name:**")
        st.write(state.patient_profile.get("name", "N/A"))
    
    with col3:
        st.write("**Age:**")
        st.write(state.patient_profile.get("age", "N/A"))
    
    with col4:
        st.write("**MRN:**")
        st.write(state.patient_profile.get("mrn", "N/A"))

def display_chat_history(state: WorkflowState, phase: Phase):
    """Display chat history for a phase."""
    phase_history = state.get_phase_chat_history(phase.value)
    
    if phase_history:
        st.subheader("📝 Phase History")
        for msg in phase_history:
            if msg["role"] == "user":
                with st.chat_message("user"):
                    st.write(msg["content"])
            else:
                with st.chat_message("assistant"):
                    st.write(msg["content"])

def display_structured_output(state: WorkflowState, phase: Phase):
    """Display structured output for a phase."""
    output = state.phase_outputs.get(phase.value, {})
    
    if output:
        st.subheader("📊 Phase Output")
        with st.expander("View Output", expanded=False):
            st.json(output)

def save_current_state():
    """Save current state to storage."""
    if st.session_state.current_state:
        st.session_state.storage.save_state(st.session_state.current_state)
