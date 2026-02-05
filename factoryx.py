import os
from datetime import datetime
from dotenv import load_dotenv

# Load .env if present
load_dotenv()

DEFAULT_NICHE = os.getenv("FACTORYX_DEFAULT_NICHE", "ai-tools-for-small-business")
DEFAULT_OFFER = os.getenv("FACTORYX_DEFAULT_OFFER", "simple-setup-service")

def generate_niche_ideas(base_niche: str):
    return [
        f"{base_niche}-email-automation",
        f"{base_niche}-lead-generation",
        f"{base_niche}-review-responders",
    ]

def design_offer(niche: str, base_offer: str):
    return {
        "niche": niche,
        "name": f"{niche} {base_offer}",
        "description": f"We set up and configure {niche} tools for you in 48 hours.",
        "price_usd": 97,
        "delivery_time_days": 2,
    }

def generate_assets(offer: dict):
    name = offer["name"]
    price = offer["price_usd"]

    landing_copy = f"""
    # {name}

    Problem: You waste hours trying to choose and configure AI tools.

    Solution: We do all the setup for you in 48 hours, end-to-end.

    What you get:
    - Tool selection and setup
    - Simple SOP so you can reuse the process
    - 7 days of basic support

    Price: ${price} one time.
    """

    email = f"""
    Subject: Quick {offer['niche']} setup in 48 hours

    Hi there,

    If you've been wanting to use AI tools for your business but keep putting it off,
    I offer a simple done-for-you setup for just ${price}.

    Reply 'YES' if you want details.
    """

    post = f"""
    Tired of overthinking AI tools?

    I set up a complete {offer['niche']} stack for you in 48 hours for ${price}.
    DM me 'SETUP' and I'll send details.
    """

    return {
        "landing.md": landing_copy.strip(),
        "email.txt": email.strip(),
        "post.txt": post.strip(),
    }

def run_cycle():
    from datetime import datetime, timezone  # at top of file

# ...

timestamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")


    base_niche = DEFAULT_NICHE
    base_offer = DEFAULT_OFFER

    niches = generate_niche_ideas(base_niche)
    chosen = niches[0]

    offer = design_offer(chosen, base_offer)
    assets = generate_assets(offer)

    output_dir = os.path.join("output", timestamp)
    os.makedirs(output_dir, exist_ok=True)

    summary_path = os.path.join(output_dir, "summary.txt")
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write(f"Niche: {offer['niche']}\n")
        f.write(f"Offer: {offer['name']}\n")
        f.write(f"Price: ${offer['price_usd']}\n")

    for filename, content in assets.items():
        path = os.path.join(output_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

    print(f"[FactoryX] New cycle created in {output_dir}")

if __name__ == "__main__":
    run_cycle()
