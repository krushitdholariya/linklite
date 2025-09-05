// Copyright (c) 2025, kd and contributors
// For license information, please see license.txt

frappe.ui.form.on("Short Link", {
	refresh(frm) {
        frm.sidebar
        .add_user_action(__("Copy short link"))
        .attr("href","#")
        .on("click",()=>{
            frappe.utils.copy_to_clipboard(frm.doc.short_link_url, __("Short link copied"))
        })
	},
});
