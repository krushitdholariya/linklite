import frappe

@frappe.whitelist()
def get_link_stats():
    data = frappe.db.sql("""
        SELECT 
            sl.name as short_link,
            sl.destination_url,
            sl.short_link_url,
            COUNT(slc.name) as click_count
        FROM `tabShort Link` sl
        LEFT JOIN `tabShort Link Click` slc ON slc.link = sl.name
        GROUP BY sl.name, sl.destination_url, sl.short_link_url
        ORDER BY click_count DESC
    """, as_dict=True)

    return data

@frappe.whitelist()
def get_clicks_for_url(destination_url: str):
    data = frappe.db.sql("""
        SELECT 
            sl.destination_url,
            sl.short_link_url,
            COUNT(slc.name) as total_clicks
        FROM `tabShort Link` sl
        LEFT JOIN `tabShort Link Click` slc ON slc.link = sl.name
        WHERE sl.destination_url = %s
        GROUP BY sl.destination_url, sl.short_link_url
    """, (destination_url,), as_dict=True)

    return data

@frappe.whitelist()
def get_click_stats_by_short_link(short_link: str):
    """
    Get total clicks for a specific short_link
    """
    data = frappe.db.sql("""
        SELECT 
            sl.name as short_link,
            sl.destination_url,
            sl.short_link_url,
            COUNT(slc.name) as total_clicks
        FROM `tabShort Link` sl
        LEFT JOIN `tabShort Link Click` slc ON slc.link = sl.name
        WHERE sl.name = %s
        GROUP BY sl.name, sl.destination_url, sl.short_link_url
    """, (short_link,), as_dict=True)

    return data