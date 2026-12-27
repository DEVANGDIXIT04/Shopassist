# ShopAssist – Project Context

## What this project is
A customer support assistant for a fictional online store.
The agent uses tools to look up real data (orders, stock, policies) instead of just chatting.

The original course uses Claude. This rebuild uses **Grok**.

## Course mapping
| Claude / CCDV-F | This project |
| --- | --- |
| `ANTHROPIC_API_KEY` | `XAI_API_KEY` |
| `anthropic` SDK | OpenAI SDK pointed at `https://api.grok.com/v1` |
| `messages.create` | `responses.create` |
| `stop_reason` | `status` (`completed` / `incomplete`) |
| `max_tokens` | `max_output_tokens` |
| `claude-sonnet-5-6` | `grok-4.3` |

## Domain
Store: ShopAssist Demo Store
Orders later: `ORD-12345678`, `ORD-87654321`

## Conventions
- Python
- API key only in `.env` as `XAI_API_KEY`
- Keep tools small and well-described
- Handle tool errors clearly

## Progress
- [x] Skeleton
- [x] First request (ran: status completed)
- [x] Conversation state
- [x] Chat UI
- [ ] System prompt
- [ ] Order lookup tool
- [ ] Agent loop
- [ ] Escalation
- [ ] Evaluation
