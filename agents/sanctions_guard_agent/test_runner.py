import asyncio
from google.adk.runners import InMemoryRunner
from google.genai import types
from agent import root_agent


async def main():
    runner = InMemoryRunner(agent=root_agent, app_name="sanctions_guard_test")
    session = await runner.session_service.create_session(
        app_name="sanctions_guard_test", user_id="eu_auditor"
    )
    prompt = (
        "Check vendor VND-1003 with IBAN BE68539007547034 for an invoice of 64,000 EUR. "
        "Is the IBAN valid in SEPA and can we release the payment?"
    )
    print(f"User Prompt:\n{prompt}\n---")
    async for event in runner.run_async(
        user_id="eu_auditor",
        session_id=session.id,
        new_message=types.Content(role="user", parts=[types.Part.from_text(text=prompt)]),
    ):
        if event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    print(part.text)


if __name__ == "__main__":
    asyncio.run(main())
