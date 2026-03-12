"""Main Streamlit application for Phases 12-16 Care Planning."""
import streamlit as st
import sys
import os
from pathlib import Path

# Add the project root to Python path
ROOT_DIR = Path(__file__).parent
sys.path.insert(0, str(ROOT_DIR))

# Now import local modules
from backend.enums import Phase
from backend.state import WorkflowState
from storage import StateStorage
from ui.shared import (
    initialize_session_state, 
    load_or_create_session, 
    display_phase_header, 
    display_patient_summary,
    save_current_state
)
from ui.phase12_Ui import render_phase12
from ui.phase13_Ui import render_phase13
from ui.phase14_Ui import render_phase14
from ui.phase15_Ui import render_phase15
from ui.phase16_Ui import render_phase16

# Page configuration
st.set_page_config(
    page_title="AI Care Planning System - Phases 12-16",
    page_icon="🏥",
    layout="wide"
)

# Initialize session state
initialize_session_state()

# Sidebar
with st.sidebar:
    st.title("🏥 Care Planning Workflow")
    st.markdown("---")
    
    # Session management
    st.subheader("Sessions")
    
    # Get active sessions
    try:
        active_sessions = st.session_state.storage.list_active_sessions()
        
        if active_sessions:
            session_options = {s["state_id"]: f"Session {s['state_id'][:8]} - {s['current_phase']}" 
                              for s in active_sessions}
            selected_session = st.selectbox(
                "Load existing session",
                options=["New Session"] + list(session_options.keys()),
                format_func=lambda x: "New Session" if x == "New Session" else session_options.get(x, x)
            )
            
            if selected_session != "New Session" and selected_session != st.session_state.get("current_session_id"):
                st.session_state.current_state = st.session_state.storage.get_state(selected_session)
                st.session_state.current_session_id = selected_session
                st.rerun()
        else:
            st.info("No active sessions")
    except Exception as e:
        st.error(f"Error loading sessions: {str(e)}")
    
    if st.button("🗑️ Clear Current Session"):
        if st.session_state.current_state:
            st.session_state.storage.delete_session(st.session_state.current_state.state_id)
            st.session_state.current_state = None
            st.rerun()
    
    st.markdown("---")
    
    # System status
    st.subheader("System Status")
    if st.session_state.current_state:
        st.success(f"Active Session: {st.session_state.current_state.state_id[:8]}")
        st.info(f"Current Phase: {st.session_state.current_state.current_phase.value}")
        st.info(f"Completed: {len(st.session_state.current_state.completed_phases)}/5 phases")
    else:
        st.warning("No active session")

# Main content
if not st.session_state.current_state:
    # Start new session
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.title("🏥 AI Care Planning System")
        st.markdown("---")
        st.markdown("""
        ### Comprehensive Care Planning for Complex Patients
        
        This system guides healthcare teams through a structured care planning process with specialized AI agents:
        
        - **📋 Phase 12:** Diagnostic Synthesis (Consolidate findings)
        - **📊 Phase 13:** Risk Stratification (Quantify risks)
        - **📖 Phase 14:** Clinical Decision Support (Match guidelines)
        - **👥 Phase 15:** Care Team Assembly (Build team)
        - **🎯 Phase 16:** Care Plan Creation (Document plan)
        
        **Patient Case:** Mogli Patel (M, 62) - Multi-morbid chronic care
        """)
        
        if st.button("Start New Care Planning Session", use_container_width=True):
            st.session_state.current_state = load_or_create_session()
            st.rerun()
else:
    # Display active phase
    display_phase_header(st.session_state.current_state)
    st.markdown("---")
    
    st.markdown("**Patient Info**")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.write(f"**ID:** {st.session_state.current_state.patient_profile.get('patient_id', 'N/A')}")
    with col2:
        st.write(f"**Name:** {st.session_state.current_state.patient_profile.get('name', 'N/A')}")
    with col3:
        st.write(f"**Age:** {st.session_state.current_state.patient_profile.get('age', 'N/A')}")
    with col4:
        st.write(f"**MRN:** {st.session_state.current_state.patient_profile.get('mrn', 'N/A')}")
    st.markdown("---")
    
    # Route to appropriate phase UI
    current_phase = st.session_state.current_state.current_phase
    
    if current_phase == Phase.DIAGNOSTIC_SYNTHESIS:
        render_phase12()
    elif current_phase == Phase.RISK_STRATIFICATION:
        render_phase13()
    elif current_phase == Phase.CLINICAL_DECISION_SUPPORT:
        render_phase14()
    elif current_phase == Phase.CARE_TEAM_ASSEMBLY:
        render_phase15()
    elif current_phase == Phase.CARE_PLAN_CREATION:
        render_phase16()
    elif current_phase == Phase.COMPLETED:
        st.success("✅ Care Planning Workflow Completed!")
        st.balloons()
        if st.button("Start New Session"):
            st.session_state.current_state = None
            st.rerun()
