# Day 8 — Telegram, Instagram, Website, and Owner Email

## Objective
Make RentVerse available through several customer channels while every channel uses the same AI agent and central MongoDB database.

## Architecture
Telegram bot ─┐
Instagram DM ──┼→ Channel adapter → Shared RentVerse agent → Rental tools → MongoDB
Website chat ─┘                                      └→ Owner email notification

## Channel responsibilities
- Receive a message and identify its channel sender.
- Convert it to one common message format.
- Send it to the same RentVerse agent.
- Return the answer through the same channel.
- Never keep a separate inventory or booking database per channel.

## Setup
- Telegram: create a bot using BotFather, store the token securely, configure webhook and reply sender.
- Instagram: configure an eligible Meta app, Instagram messaging permissions, access token, webhook subscription, and verification.
- Website: add a chat widget that calls a secured HTTPS backend endpoint.
- Owner email: configure SMTP host, port, sender credentials, and owner recipient.

Run `python Day-8/task.py` for a local adapter demonstration. Live channels require provider credentials, webhook verification, HTTPS hosting, and outbound send APIs. Never commit tokens, passwords, or customer data.
