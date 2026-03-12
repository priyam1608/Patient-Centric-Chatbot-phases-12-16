"""Phase 16: Care Plan Creation UI"""
import streamlit as st
import sys
import os
import json

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.phase16 import Phase16CarePlanAgent
from backend.enums import Phase
from ui.shared import (
    display_chat_history,
    display_structured_output,
    save_current_state
)

def render_phase16():
    """Render Phase 16 UI."""
    if "current_state" not in st.session_state or not st.session_state.current_state:
        st.error("No active session")
        return

    state = st.session_state.current_state

    # Phase already completed
    if Phase.CARE_PLAN_CREATION in state.completed_phases:
        st.success("✅ Phase 16 is already completed!")
        st.balloons()
        
        # Display final care plan
        output = state.phase_outputs.get(Phase.CARE_PLAN_CREATION.value, {})
        if output and "care_plan" in output:
            st.subheader("📋 Final Care Plan")
            care_plan = output["care_plan"]
            
            # Safe key extraction with defaults
            patient_name = care_plan.get('patient_name', 'Unknown')
            patient_id = care_plan.get('patient_id', 'N/A')
            care_team_lead = care_plan.get('care_team_lead', 'TBD')
            plan_date = care_plan.get('plan_date', 'N/A')
            problems = care_plan.get('problems', [])
            follow_up_schedule = care_plan.get('follow_up_schedule', {})
            
            st.write(f"**Patient:** {patient_name} (ID: {patient_id})")
            st.write(f"**Team Lead:** {care_team_lead}")
            st.write(f"**Plan Date:** {plan_date}")
            
            st.markdown("---")
            st.subheader("Active Problems & Goals")
            
            for problem in problems:
                with st.expander(f"🏥 {problem.get('problem', 'Problem')}"):
                    st.write(f"**Goal:** {problem.get('goal', 'N/A')}")
                    st.write(f"**Frequency:** {problem.get('frequency', 'N/A')}")
                    
                    st.write("**Interventions:**")
                    for intervention in problem.get('interventions', []):
                        st.write(f"- {intervention}")
                    
                    st.write("**Monitoring:**")
                    for monitor in problem.get('monitoring', []):
                        st.write(f"- {monitor}")
            
            st.markdown("---")
            st.subheader("Follow-up Schedule")
            
            if follow_up_schedule:
                cols = st.columns(2)
                for i, (specialty, frequency) in enumerate(follow_up_schedule.items()):
                    with cols[i % 2]:
                        st.write(f"**{specialty.title().replace('_', ' ')}**")
                        st.write(f"Every {frequency}")
            else:
                st.info("No follow-up schedule defined")
            
            st.markdown("---")
            
            # Download care plan
            care_plan_json = json.dumps(care_plan, indent=2)
            st.download_button(
                label="📥 Download Care Plan (JSON)",
                data=care_plan_json,
                file_name=f"care_plan_{patient_id}_{plan_date}.json",
                mime="application/json"
            )
        
        if st.button("Start New Care Planning Session"):
            st.session_state.current_state = None
            st.rerun()
        return

    # Initialize agent
    if (
        "phase16_agent" not in st.session_state
        or st.session_state.phase16_agent.state.state_id != state.state_id
    ):
        st.session_state.phase16_agent = Phase16CarePlanAgent(state)

    agent = st.session_state.phase16_agent

    # Chat history
    display_chat_history(state, Phase.CARE_PLAN_CREATION)

    display_structured_output(state, Phase.CARE_PLAN_CREATION)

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
                    with st.spinner("Creating comprehensive care plan..."):
                        result = agent.process_input(question)
                        response_text = result.get("response", "Care plan created")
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
                    st.success("✅ Phase 16 completed! Workflow finished.")

                # No rerun if not completed

    # Chat Input
    user_input = st.chat_input("Ask a question about the care plan...", key="chat_input_phase16")

    if user_input:
        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Generating care plan..."):
                result = agent.process_input(user_input)
                response_text = result.get("response", "Plan generated")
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
            st.success("✅ Phase 16 completed! Workflow finished.")
            st.rerun()

    # Option to complete phase manually
    if not Phase.CARE_PLAN_CREATION in state.completed_phases:
        st.markdown("---")
        if st.button("✅ Complete Phase and Finish Workflow", use_container_width=True):
            state.mark_phase_completed(agent.phase)
            save_current_state()
            st.success("✅ Phase 16 completed! Workflow finished.")
            st.rerun()
