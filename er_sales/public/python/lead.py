import frappe
from erpnext.crm.doctype.lead.lead import Lead


class LeadOverride(Lead):
	@frappe.whitelist()
	def set_geolocation(self):
		"""Set geolocation address from latitude and longitude coordinates"""
		
		# if not allow_geolocation:
		# 	print(" RETURNING: allow_geolocation_tracking is False \n\n")
		# 	return

		# if not (self.custom_latitude and self.custom_longitude):
		# 	print(" RETURNING: custom_latitude or custom_longitude is empty \n\n")
		# 	return

		print(" SETTING custom_geolocation \n\n")
		self.custom_geolocation = frappe.json.dumps(
			{
				"type": "FeatureCollection",
				"features": [
					{
						"type": "Feature",
						"properties": {},
						# geojson needs coordinates in reverse order: long, lat instead of lat, long
						"geometry": {"type": "Point", "coordinates": [self.custom_longitude, self.custom_latitude]},
					}
				],
			}
		)


def after_insert(self, method):
    print("\n\n after_insert \n\n")
    # if not self.custom_address_line_1:
    #     return
    
    address = frappe.get_doc({
		'doctype': 'Address',
        'address_title': self.custom_address_title,
        'address_type': self.custom_address_type,
        'address_line1': self.custom_address_line_1,
        'address_line2': self.custom_address_line_2,
        'city': self.custom_citytown,
        'state': self.custom_er_stateprovince,
        'country': self.custom_er_country,
        'pincode': self.custom_postal_code,
        'is_your_company_address': 0,
		"is_primary_address": self.custom_is_primary_address,
		"is_shipping_address": self.custom_is_shipping_address,
        'links': [
            {
                'link_doctype': 'Lead',
                'link_name': self.name
            }
        ]
    })
    address.insert()
