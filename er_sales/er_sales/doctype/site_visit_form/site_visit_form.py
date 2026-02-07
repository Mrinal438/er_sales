# Copyright (c) 2026, Mannlowe and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class SiteVisitForm(Document):

    def before_save(self):
        self.created_on = frappe.utils.now()