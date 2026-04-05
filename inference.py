import os
import asyncio
from my_env.env import CustomerSupportEnv
from my_env.models import Action

MAX_STEPS = 10

async def run_env():
    env = CustomerSupportEnv()
    obs = env.reset()
    rewards = []
    print(f"[START] task=email-triage env=customer_support model=baseline")

    for step in range(1, MAX_STEPS+1):
        if env.done:
            break
        # Simple baseline: classify by keywords, simple response
        if "order" in obs.email_text.lower():
            classification = "high"
        elif "password" in obs.email_text.lower():
            classification = "low"
        else:
            classification = "medium"
        response = f"Thank you for your email regarding '{obs.email_text[:20]}...'. We will handle it promptly."

        action = Action(classification=classification, response=response)
        obs, reward, done, info = env.step(action)

        rewards.append(reward.reward)
        print(f"[STEP] step={step} action={action.dict()} reward={reward.reward:.2f} done={done} error=null")

    score = sum(rewards) / len(rewards) if rewards else 0
    print(f"[END] success={score>0.5} steps={len(rewards)} score={score:.3f} rewards={','.join(f'{r:.2f}' for r in rewards)}")

if __name__ == "__main__":
    asyncio.run(run_env())