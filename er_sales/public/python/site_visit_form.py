import frappe


def before_save(self, method):
    print('\n\n ---Helloo -- \n\n')
    self.created_on = frappe.utils.now()