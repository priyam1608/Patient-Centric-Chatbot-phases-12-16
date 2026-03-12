"""Phase 15: Care Team Assembly UI"""
import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.phase15 import Phase15CareTeamAgent
from backend.enums import Phase
from ui.shared import (
    display_chat_history,
    display_structured_output,
    save_current_state
)

def render_phase15():
    """Render Phase 15 UI."""
    if "current_state" not in st.session_state or not st.session_state.current_state:
        st.error("No active session")
        return

    state = st.session_state.current_state

    # Phase already completed
    if Phase.CARE_TEAM_ASSEMBLY in state.completed_phases:
        st.success("✅ Phase 15 is already completed!")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⏭️ Go to Next Phase", key="next_btn_15", use_container_width=True):
                state.advance_to_next_phase()
                save_current_state()
                st.session_state.current_state = state
                st.balloons()
        return

    # Initialize agent
    if (
        "phase15_agent" not in st.session_state
        or st.session_state.phase15_agent.state.state_id != state.state_id
    ):
        st.session_state.phase15_agent = Phase15CareTeamAgent(state)

    agent = st.session_state.phase15_agent

    # Chat history
    display_chat_history(state, Phase.CARE_TEAM_ASSEMBLY)

    display_structured_output(state, Phase.CARE_TEAM_ASSEMBLY)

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
                    with st.spinner("Building care team..."):
                        result = agent.process_input(question)
                        response_text = result.get("response", "Team assembly complete")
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
                    st.success("✅ Phase 15 completed!")
                    st.rerun()

                # No rerun if not completed

    # Chat Input
    user_input = st.chat_input("Ask a question about the care team...", key="chat_input_phase15")

    if user_input:
        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Assembling optimal care team..."):
                result = agent.process_input(user_input)
                response_text = result.get("response", "Assembly complete")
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
            st.success("✅ Phase 15 completed!")
            st.rerun()

    # Option to complete phase manually
    if not Phase.CARE_TEAM_ASSEMBLY in state.completed_phases:
        st.markdown("---")
        if st.button("✅ Complete Phase", use_container_width=True):
            state.mark_phase_completed(agent.phase)
            save_current_state()
            st.success("✅ Phase 15 completed!")
            # No st.rerun() here
    
    # Next Phase button only if completed
    if Phase.CARE_TEAM_ASSEMBLY in state.completed_phases:
        st.markdown("---")
        if st.button("➡️ Next Phase", use_container_width=True, key="advance_phase15"):
            state.advance_to_next_phase()
            save_current_state()
            st.session_state.current_state = state
            st.success(f"✅ Advancing to Phase 16 ({state.current_phase.value})")
            st.stop()  # Stop execution instead of rerun
