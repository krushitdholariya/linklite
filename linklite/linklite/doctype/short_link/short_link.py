# Copyright (c) 2025, kd and contributors
# For license information, please see license.txt

import frappe, random, string
from frappe.model.document import Document


class ShortLink(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		description: DF.SmallText | None
		destination_url: DF.Data
		short_link: DF.Data
	# end: auto-generated type
	def autoname(self):
		random_id = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
		base_url = frappe.utils.get_url().rstrip('/')
		self.name = random_id  # only name should be set here
		self.short_link_url = f"{base_url}/{self.name}"

	