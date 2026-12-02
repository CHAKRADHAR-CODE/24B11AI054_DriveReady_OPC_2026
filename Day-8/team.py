"""Day 8: responsibility split for a RentVerse integration team."""
TEAM_TASKS={
 "backend":"One MongoDB catalogue, availability service, booking API, authentication, and owner notifications.",
 "ai":"Multilingual intent detection, chat memory, policy RAG, and agent-to-tool routing.",
 "telegram":"Telegram webhook, message normalization, and reply sender.",
 "instagram":"Meta app permissions, webhook validation, and Instagram reply sender.",
 "website":"Customer chat widget connected to the secured backend.",
 "operations":"Maintain owner-approved inventory, rates, offers, rental terms, and contact settings.",
 "testing":"Test categories, languages, booking/payment states, and all channel flows."
}
if __name__=="__main__":
    for role,task in TEAM_TASKS.items(): print(f"{role.upper()}: {task}")
