"""Футер постов: Telegram сохраняет лид-магнит, MAX ведёт в «Оптимизатор»."""
import os

TG_BOT = os.environ.get("BOT_USERNAME", "").lstrip("@")

TG_TEXT = (
    "\n\n👇 Приветственный бонус: 5 готовых n8n-воркфлоу (импорт в n8n за минуту) "
    "— бесплатно после подписки:\n"
)
TG_LINK = "https://t.me/{bot}?start={src}"

MAX_CTA_MARK = "👇 Приветственный бонус: после подписки вам будет открыт доступ к боту"
MAX_BOT_URL = "https://max.ru/se14730534_1_bot"
MAX_TEXT = (
    f"\n\n{MAX_CTA_MARK} «Оптимизатор» — бесплатному инструменту, "
    "который помогает оптимизировать ваши рабочие процессы. Шесть коротких "
    "вопросов. На выходе: часы рутины, их стоимость, экономия и чек-лист "
    f"внедрения.\n{MAX_BOT_URL}"
)


def append_max_cta(text):
    """Гарантировать новый MAX CTA независимо от того, каким публикатором вызвано."""
    text = str(text or "").rstrip()
    if MAX_CTA_MARK in text:
        return text
    return text + MAX_TEXT


def footer(source="auto", platform="tg"):
    src = "video" if source == "video" else "auto"
    if platform == "max":
        return MAX_TEXT
    if not TG_BOT:
        return ""
    return TG_TEXT + TG_LINK.format(bot=TG_BOT, src=src)
