# COPPA Child Safety & Data Privacy Guidelines

## Core Principles
1. **Zero Personal Identifiable Information (PII)**:
   - Do NOT collect, store, or log student full names, email addresses, precise geolocation, phone numbers, or social media handles.
   - Session identifiers must be transient UUIDs generated in memory.

2. **Kid-Safe Content Guardrails**:
   - All tutor dialogue, hints, questions, and jokes must strictly adhere to G-rated family standards.
   - Socratic encouragement must be positive, constructive, and non-judgmental.

3. **Speech & Audio Privacy**:
   - Speech processing (STT & TTS) should leverage native browser Web Speech APIs.
   - Audio streams must never be stored on server disks or shared with third parties.

4. **Parental Control & Transparent UI**:
   - Audio feedback and microphone controls must be clearly visible with physical toggles (VoiceOrb mute/unmute).
   - Time spent and streak indicators focus on effort and learning milestones rather than addictive gamification loops.
