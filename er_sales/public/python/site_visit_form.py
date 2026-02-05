import frappe


def before_save(self, method):
    self.created_on = frappe.utils.now()