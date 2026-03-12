"""Phase 12: Diagnostic Synthesis UI"""
import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.phase12 import Phase12DiagnosticSynthesisAgent
from backend.enums import Phase
from ui.shared import (
    display_chat_history,
    display_structured_output,
    save_current_state
)

def render_phase12():
    """Render Phase 12 UI."""
    if "current_state" not in st.session_state or not st.session_state.current_state:
        st.error("No active session")
        return

    state = st.session_state.current_state

    # Phase already completed
    if Phase.DIAGNOSTIC_SYNTHESIS in state.completed_phases:
        st.success("✅ Phase 12 is already completed!")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⏭️ Go to Next Phase", key="next_btn_12", use_container_width=True):
                state.advance_to_next_phase()
                save_current_state()
                st.session_state.current_state = state
                # Force page refresh through query params or similar
                st.balloons()
        return

    # Initialize agent
    if (
        "phase12_agent" not in st.session_state
        or st.session_state.phase12_agent.state.state_id != state.state_id
    ):
        st.session_state.phase12_agent = Phase12DiagnosticSynthesisAgent(state)

    agent = st.session_state.phase12_agent

    # Chat history
    display_chat_history(state, Phase.DIAGNOSTIC_SYNTHESIS)

    display_structured_output(state, Phase.DIAGNOSTIC_SYNTHESIS)

    st.markdown("---")

    # Suggested Questions
    questions = agent.get_suggested_questions()

    if questions:
        st.markdown("**💡 Suggested Actions**")

        cols = st.columns(min(len(questions), 3))

        for i, question in enumerate(questions[:3]):
            if cols[i % 3].button(question, key=f"suggested_{i}", use_container_width=True):
                with st.chat_message("user"):
                    st.write(question)

                with st.chat_message("assistant"):
                    with st.spinner("Analyzing..."):
                        result = agent.process_input(question)
                        response_text = result.get("response", "Processing complete")
                        # Remove JSON blocks from response
                        import re
                        json_pattern = r'```(?:json)?\s*\n?(.*?)\n?```'
                        response_text = re.sub(json_pattern, '', response_text, flags=re.DOTALL | re.IGNORECASE).strip()
                        st.write(response_text)
                
                # Display structured output outside the chat message
                output = result.get("phase_output", {})
                if output:
                    with st.expander("📊 Structured Output", expanded=False):
                        st.json(output)

                save_current_state()

                if result.get("phase_completed"):
                    state.mark_phase_completed(agent.phase)
                    save_current_state()
                    st.success("✅ Phase 12 completed!")

                # No rerun if not completed

    # Chat Input
    user_input = st.chat_input("Ask a question about diagnostic synthesis...", key="chat_input_phase12")

    if user_input:
        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing diagnostic data..."):
                result = agent.process_input(user_input)
                response_text = result.get("response", "Analysis complete")
                # Remove JSON blocks from response
                import re
                json_pattern = r'```(?:json)?\s*\n?(.*?)\n?```'
                response_text = re.sub(json_pattern, '', response_text, flags=re.DOTALL | re.IGNORECASE).strip()
                st.write(response_text)
        
        # Display structured output outside the chat message
        output = result.get("phase_output", {})
        if output:
            with st.expander("📊 Structured Output", expanded=False):
                st.json(output)

        save_current_state()

        if result.get("phase_completed"):
            state.mark_phase_completed(agent.phase)
            save_current_state()
            st.success("✅ Phase 12 completed!")
            st.rerun()

    # Option to complete phase manually
    if not Phase.DIAGNOSTIC_SYNTHESIS in state.completed_phases:
        st.markdown("---")
        if st.button("✅ Complete Phase", use_container_width=True):
            state.mark_phase_completed(agent.phase)
            save_current_state()
            st.success("✅ Phase 12 completed!")
            # No st.rerun() here
    
    # Next Phase button only if completed
    if Phase.DIAGNOSTIC_SYNTHESIS in state.completed_phases:
        st.markdown("---")
        if st.button("➡️ Next Phase", use_container_width=True, key="advance_phase12"):
            state.advance_to_next_phase()
            save_current_state()
            st.session_state.current_state = state
            st.success(f"✅ Advancing to Phase 13 ({state.current_phase.value})")
            st.stop()  # Stop execution instead of rerun
