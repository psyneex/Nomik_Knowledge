"""Generate retrieval examples for the NOMIK ReportIntent contract.

The examples contain natural-language requests and schema-validated
ReportIntent envelopes, never MongoDB pipelines.

This module writes JSONL files only. It never connects to Qdrant and never calls
an embedding or chat model.
"""

from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Any

if __package__:
    from .report_intent import ReportIntent
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from knowledge.parser.report_intent import ReportIntent


KNOWLEDGE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_FILE = KNOWLEDGE_DIR / "json_schema" / "examples.jsonl"


def _month(name: str, month: int, year: int) -> dict[str, Any]:
    return {"name": name, "month": month, "year": year}


def _intent(
    domains: list[str],
    metrics: list[str],
    grain: str,
    *,
    dimensions: list[str] | None = None,
    **values: Any,
) -> dict[str, Any]:
    return {
        "domains": domains,
        "metrics": metrics,
        "dimensions": dimensions or [],
        "grain": grain,
        **values,
    }


def _example(
    key: str,
    request: str,
    semantic_signal: str,
    intent: dict[str, Any],
) -> dict[str, Any]:
    return {
        "node_id": f"example:intent:{key}",
        "title": request,
        "embed_text": f"{request}\n{semantic_signal}",
        "user_request": request,
        "intent": intent,
    }


EXAMPLES: list[dict[str, Any]] = [
    _example(
        "sales_line_named_month",
        "ریز فروش خرداد ۱۴۰۵",
        "ریز اقلام فروش؛ ماه جلالی دقیق؛ line detail.",
        _intent(
            ["sales"],
            ["sales", "quantity", "profit"],
            "line",
            dimensions=["product"],
            detail=True,
            requested_view="grid",
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
    _example(
        "top_profit_products_named_month",
        "۱۰ کالای پرسود خرداد ۱۴۰۵",
        "رتبه‌بندی کالا بر اساس سود؛ نزولی؛ ده ردیف؛ ماه جلالی.",
        _intent(
            ["sales"],
            ["profit"],
            "product",
            dimensions=["product"],
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
            ranking={"metric": "profit", "direction": "desc", "limit": 10},
        ),
    ),
    _example(
        "top_quantity_products_named_month",
        "۱۰ کالای پرفروش تیر ۱۴۰۵ بر اساس تعداد فروش",
        "رتبه‌بندی کالا بر اساس تعداد فروخته‌شده، نه مبلغ.",
        _intent(
            ["sales"],
            ["quantity"],
            "product",
            dimensions=["product"],
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("تیر", 4, 1405)],
            },
            ranking={"metric": "quantity", "direction": "desc", "limit": 10},
        ),
    ),
    _example(
        "rolling_monthly_sales_profit",
        "میزان فروش و سود ۳ ماه گذشته به تفکیک ماه",
        "روند ماهانه فروش و سود در سه ماه rolling.",
        _intent(
            ["sales"],
            ["sales", "profit"],
            "time",
            dimensions=["time"],
            time={"period_unit": "month", "rolling_months": 3},
        ),
    ),
    _example(
        "profit_ratio_named_month_range",
        "نسبت سود به فروش دی ۱۴۰۴ تا تیر ۱۴۰۵ به تفکیک ماه",
        "نسبت درصدی سود به فروش؛ بازه شامل دو endpoint جلالی؛ ماهانه.",
        _intent(
            ["sales"],
            ["sales", "profit", "profit_ratio"],
            "time",
            dimensions=["time"],
            time={
                "period_unit": "month",
                "named_jalali_months": [
                    _month("دی", 10, 1404),
                    _month("تیر", 4, 1405),
                ],
                "named_month_range": True,
            },
        ),
    ),
    _example(
        "financial_year_summary",
        "گزارش تجمیعی سال مالی ۱۴۰۴ شامل خرید، فروش و سود کل",
        "خلاصه مالی چنددامنه؛ سال جلالی صریح؛ بدون grouping.",
        _intent(
            ["sales", "purchases"],
            ["sales", "purchases", "profit"],
            "summary",
            time={"period_unit": "year", "jalali_year": 1404},
        ),
    ),
    _example(
        "weekly_sales_comparison",
        "فروش این هفته را با هفته قبل مقایسه کن",
        "مقایسه دو بازه هفتگی هم‌تراز.",
        _intent(
            ["sales"],
            ["sales"],
            "time",
            dimensions=["time"],
            time={
                "period_unit": "week",
                "relative_scopes": ["current_week", "previous_week"],
                "comparison": True,
            },
        ),
    ),
    _example(
        "golden_customer_sales_invoices",
        "فاکتورهای فروش مشتریان گروه طلایی در خرداد ۱۴۰۵",
        "فهرست فاکتور فروش با فیلتر گروه مشتری؛ invoice grain.",
        _intent(
            ["sales"],
            ["sales"],
            "invoice",
            dimensions=["customer"],
            requested_view="grid",
            filters={"customer_group_name": "طلایی"},
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
    _example(
        "inactive_customers_rolling_days",
        "مشتریانی که در ۳۰ روز گذشته خرید نداشته‌اند همراه شماره تماس",
        "anti-join مشتری بدون خرید؛ سی روز rolling؛ مشخصات تماس.",
        _intent(
            ["sales"],
            ["record_count"],
            "customer",
            dimensions=["customer"],
            requested_view="grid",
            attributes=["name", "phone", "mobile"],
            filters={"no_activity": True},
            time={"rolling_days": 30},
        ),
    ),
    _example(
        "inactive_customers_previous_month",
        "لیست مشتریانی که ماه قبل خرید نکردن",
        "anti-join مشتری بدون خرید؛ ماه تقویمی قبل؛ relative و نه rolling.",
        _intent(
            ["sales"],
            ["record_count"],
            "customer",
            dimensions=["customer"],
            requested_view="grid",
            filters={"no_activity": True},
            time={
                "period_unit": "month",
                "relative_scopes": ["previous_month"],
            },
        ),
    ),
    _example(
        "purchase_lines_supplier_month",
        "ریز خریدهای خرداد ۱۴۰۵ از تامین کننده شرکت کاله",
        "ریز اقلام خرید با فیلتر نام تأمین‌کننده و ماه جلالی.",
        _intent(
            ["purchases"],
            ["purchases", "quantity"],
            "line",
            dimensions=["product"],
            detail=True,
            requested_view="grid",
            filters={"supplier_name": "شرکت کاله"},
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
    _example(
        "purchases_by_product_group_year",
        "میزان خرید به تفکیک گروه کالا در سال مالی ۱۴۰۴",
        "خرید گروه‌بندی‌شده بر اساس گروه کالا در سال جلالی.",
        _intent(
            ["purchases"],
            ["purchases"],
            "product_group",
            dimensions=["product_group"],
            time={"period_unit": "year", "jalali_year": 1404},
        ),
    ),
    _example(
        "sales_by_operator_month",
        "فروش خرداد ۱۴۰۵ به تفکیک صندوقدار",
        "فروش گروه‌بندی‌شده بر اساس کاربر یا صندوقدار.",
        _intent(
            ["sales"],
            ["sales"],
            "operator",
            dimensions=["operator"],
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
    _example(
        "sales_payment_channels_month",
        "مبلغ فروش نقدی، کارتی و اعتباری خرداد ۱۴۰۵",
        "ترکیب روش پرداخت؛ payment_amount و payment_channel.",
        _intent(
            ["sales"],
            ["payment_amount"],
            "payment_channel",
            dimensions=["payment_channel"],
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
    _example(
        "returned_sales_lines_month",
        "ریز مرجوعی فروش خرداد ۱۴۰۵ به تفکیک کالا",
        "مرجوعی فروش؛ line detail؛ کالا؛ ماه جلالی.",
        _intent(
            ["sales"],
            ["returns", "quantity"],
            "line",
            dimensions=["product"],
            document_state="return",
            detail=True,
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
    _example(
        "returned_purchases_supplier_month",
        "میزان مرجوعی خرید خرداد ۱۴۰۵ به تفکیک تامین کننده",
        "مرجوعی خرید گروه‌بندی‌شده بر اساس تأمین‌کننده.",
        _intent(
            ["purchases"],
            ["returns"],
            "supplier",
            dimensions=["supplier"],
            document_state="return",
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
    _example(
        "named_warehouse_stock_threshold",
        "موجودی کالاهای انبار فروشگاه که بیشتر از ۱ است",
        "موجودی snapshot؛ انبار نام‌دار؛ حد strict بیشتر از یک.",
        _intent(
            ["inventory"],
            ["inventory"],
            "product",
            dimensions=["product", "warehouse"],
            filters={"warehouse_name": "فروشگاه", "inventory_min_exclusive": 1},
        ),
    ),
    _example(
        "all_warehouse_positive_total_stock",
        "فقط کالاهایی که مجموع موجودی آنها بیشتر از صفر است",
        "مجموع موجودی همه انبارهای واقعی به تفکیک کالا؛ strict positive.",
        _intent(
            ["inventory"],
            ["inventory"],
            "product",
            dimensions=["product"],
            filters={"inventory_min_exclusive": 0},
            assumptions=["all_warehouses"],
        ),
    ),
    _example(
        "inventory_below_reorder",
        "کالاهایی که موجودی آنها کمتر از نقطه سفارش است",
        "موجودی فعلی کمتر از reorder point در همه انبارهای واقعی.",
        _intent(
            ["inventory"],
            ["inventory"],
            "product",
            dimensions=["product"],
            filters={"below_reorder_point": True},
            assumptions=["all_warehouses"],
        ),
    ),
    _example(
        "top_discount_products_month",
        "۵ کالای دارای بیشترین تخفیف در خرداد ۱۴۰۵",
        "رتبه‌بندی کالا بر اساس مبلغ تخفیف؛ پنج ردیف.",
        _intent(
            ["sales"],
            ["discount"],
            "product",
            dimensions=["product"],
            ranking={"metric": "discount", "direction": "desc", "limit": 5},
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
    _example(
        "voided_sales_invoices_month",
        "فاکتورهای فروش باطل شده خرداد ۱۴۰۵ همراه مبلغ و مشتری",
        "اسناد فروش باطل؛ invoice grid؛ مشتری؛ ماه جلالی.",
        _intent(
            ["sales"],
            ["sales"],
            "invoice",
            dimensions=["customer"],
            document_state="voided",
            requested_view="grid",
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
    _example(
        "monthly_sales_named_range",
        "میزان فروش فروردین تا تیر ۱۴۰۵ به تفکیک ماه",
        "فروش ماهانه در بازه شامل endpointهای فروردین و تیر.",
        _intent(
            ["sales"],
            ["sales"],
            "time",
            dimensions=["time"],
            time={
                "period_unit": "month",
                "named_jalali_months": [
                    _month("فروردین", 1, 1405),
                    _month("تیر", 4, 1405),
                ],
                "named_month_range": True,
            },
        ),
    ),
    _example(
        "golden_customer_directory",
        "لیست مشتریان طلایی",
        "master customer directory؛ گروه طلایی؛ فقط فعال؛ بدون زمان.",
        _intent(
            ["customers"],
            ["record_count"],
            "customer",
            dimensions=["customer"],
            requested_view="grid",
            attributes=["name", "mobile", "group"],
            filters={"customer_group_name": "طلایی", "active_only": True},
            assumptions=["active_records_only"],
        ),
    ),
    _example(
        "available_store_inventory",
        "کالاهایی که در فروشگاه موجود داریم",
        "موجودی قابل فروش؛ انبار فروشگاه؛ threshold مثبت inferred.",
        _intent(
            ["inventory"],
            ["inventory"],
            "product",
            dimensions=["product", "warehouse"],
            filters={"warehouse_name": "فروشگاه", "inventory_min_exclusive": 0},
            assumptions=["positive_stock"],
        ),
    ),
    _example(
        "mixed_language_monthly_sales",
        "show me میزان sale از فروردین تا تیر 1405 monthly",
        "درخواست چندزبانه فارسی و انگلیسی؛ فروش ماهانه؛ بازه جلالی.",
        _intent(
            ["sales"],
            ["sales"],
            "time",
            dimensions=["time"],
            time={
                "period_unit": "month",
                "named_jalali_months": [
                    _month("فروردین", 1, 1405),
                    _month("تیر", 4, 1405),
                ],
                "named_month_range": True,
            },
        ),
    ),
    _example(
        "generic_financial_overview",
        "یک گزارش بده",
        "درخواست کاملاً عمومی؛ overview خرید فروش سود در سال جاری.",
        _intent(
            ["sales", "purchases"],
            ["sales", "purchases", "profit"],
            "summary",
            time={"period_unit": "year", "relative_scopes": ["current_year"]},
            assumptions=["current_financial_year", "default_financial_overview"],
        ),
    ),
    _example(
        "active_supplier_directory",
        "لیست تامین‌کنندگان همراه شماره تماس",
        "master supplier directory؛ فعال؛ تلفن و موبایل؛ بدون زمان.",
        _intent(
            ["suppliers"],
            ["record_count"],
            "supplier",
            dimensions=["supplier"],
            requested_view="grid",
            attributes=["name", "phone", "mobile"],
            filters={"active_only": True},
            assumptions=["active_records_only"],
        ),
    ),
    _example(
        "product_catalog",
        "فهرست کالاها همراه کد و قیمت فروش",
        "master product catalog؛ نه موجودی؛ کد و قیمت فروش.",
        _intent(
            ["products"],
            ["record_count"],
            "product",
            dimensions=["product"],
            requested_view="grid",
            attributes=["name", "code", "sale_price"],
        ),
    ),
    _example(
        "sales_without_time_default",
        "میزان فروش را نشان بده",
        "گزارش تراکنشی بدون زمان؛ سال مالی جاری تا امروز.",
        _intent(
            ["sales"],
            ["sales"],
            "summary",
            time={"period_unit": "year", "relative_scopes": ["current_year"]},
            assumptions=["current_financial_year"],
        ),
    ),
    _example(
        "inventory_all_warehouses_default",
        "موجودی کالاها",
        "موجودی snapshot همه انبارهای واقعی؛ صفر نیز مجاز؛ بدون زمان.",
        _intent(
            ["inventory"],
            ["inventory"],
            "product",
            dimensions=["product", "warehouse"],
            assumptions=["all_warehouses"],
        ),
    ),
    _example(
        "default_top_ten_profit",
        "پرسودترین کالاها را نشان بده",
        "رتبه‌بندی کالا بر اساس سود؛ تعداد نامشخص و default ده؛ سال جاری.",
        _intent(
            ["sales"],
            ["profit"],
            "product",
            dimensions=["product"],
            ranking={"metric": "profit", "direction": "desc", "limit": 10},
            time={"period_unit": "year", "relative_scopes": ["current_year"]},
            assumptions=["current_financial_year", "default_top_10"],
        ),
    ),
    _example(
        "previous_month_profit_ratio",
        "نسبت بین فروش و سود ماه گذشته",
        "نسبت درصدی سود به فروش در ماه جلالی قبلی.",
        _intent(
            ["sales"],
            ["sales", "profit", "profit_ratio"],
            "summary",
            time={"period_unit": "month", "relative_scopes": ["previous_month"]},
        ),
    ),
    _example(
        "daily_sales_current_month",
        "فروش روزانه این ماه را نموداری نمایش بده",
        "روند فروش روزانه ماه جاری؛ chart.",
        _intent(
            ["sales"],
            ["sales"],
            "time",
            dimensions=["time"],
            requested_view="chart",
            time={"period_unit": "day", "relative_scopes": ["current_month"]},
        ),
    ),
    _example(
        "returned_sales_previous_month",
        "مبلغ مرجوعی فروش ماه قبل",
        "جمع مبلغ اسناد مرجوعی فروش در ماه قبلی.",
        _intent(
            ["sales"],
            ["returns"],
            "summary",
            document_state="return",
            time={"period_unit": "month", "relative_scopes": ["previous_month"]},
        ),
    ),
    _example(
        "customer_sales_named_month",
        "فروش خرداد ۱۴۰۵ به تفکیک مشتری",
        "فروش گروه‌بندی‌شده بر اساس مشتری در ماه جلالی.",
        _intent(
            ["sales"],
            ["sales"],
            "customer",
            dimensions=["customer"],
            time={
                "period_unit": "month",
                "named_jalali_months": [_month("خرداد", 3, 1405)],
            },
        ),
    ),
]


def _build_node(example: dict[str, Any]) -> dict[str, Any]:
    intent = ReportIntent.model_validate(
        {**example["intent"], "title": example["user_request"]}
    )
    envelope = {
        "status": "ready",
        "intent": intent.model_dump(mode="json"),
        "question": None,
    }
    return {
        "node_type": "example",
        "node_id": example["node_id"],
        "title": example["title"],
        "source_file": "examples.jsonl",
        "embed_text": example["embed_text"],
        "catalog_text": (
            f"SEMANTIC REPORT INTENT EXAMPLE\n"
            f"USER REQUEST:\n{example['user_request']}\n"
            "AI OUTPUT (ReportIntent only; never a database query):\n"
            f"{json.dumps(envelope, ensure_ascii=False, separators=(',', ':'))}"
        ),
    }


def generate_examples() -> list[dict[str, Any]]:
    ids = [example["node_id"] for example in EXAMPLES]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate example node IDs")
    nodes = [_build_node(example) for example in EXAMPLES]
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(
        "".join(json.dumps(node, ensure_ascii=False) + "\n" for node in nodes),
        encoding="utf-8",
    )
    return nodes


def main() -> None:
    nodes = generate_examples()
    print(f"  examples.jsonl: {len(nodes)} semantic Intent examples written")


if __name__ == "__main__":
    main()
