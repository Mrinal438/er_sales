frappe.ui.form.on("Lead", {

    refresh: async function(frm) {

        // Fetch geolocation only once when form is new and location is not already set
        if (frm.doc.__islocal && !frm.doc.custom_latitude) {
			console.log("\n true!! \n");
            fetch_geolocation(frm);
        }

		// Override the Opportunity button to skip Create Prospect fields
		if (!frm.is_new() && frm.doc.__onload && !frm.doc.__onload.is_customer) {
			// Remove the default Opportunity button
			frm.remove_custom_button(__("Opportunity"), __("Create"));
			
			// Add custom Opportunity button with our override
			frm.add_custom_button(__("Opportunity"), function() {
				custom_make_opportunity(frm);
			}, __("Create"));
		}
    }

});


async function custom_make_opportunity(frm) {
	console.log("\n Custom make_opportunity \n");
	await frm.reload_doc();

	let existing_contact = (
		await frappe.db.get_value(
			"Contact",
			{
				first_name: frm.doc.first_name || frm.doc.lead_name,
				last_name: frm.doc.last_name,
			},
			"name"
		)
	).message?.name;

	let fields = [];
	if (!existing_contact) {
		fields.push({
			label: "Create Contact",
			fieldname: "create_contact",
			fieldtype: "Check",
			default: "1",
		});
	}

	if (fields.length) {
		const d = new frappe.ui.Dialog({
			title: __("Create Opportunity"),
			fields: fields,
			primary_action: function (data) {
				frappe.call({
					method: "create_prospect_and_contact",
					doc: frm.doc,
					args: {
						data: data,
					},
					freeze: true,
					callback: function (r) {
						if (!r.exc) {
							frappe.model.open_mapped_doc({
								method: "erpnext.crm.doctype.lead.lead.make_opportunity",
								frm: frm,
							});
						}
						d.hide();
					},
				});
			},
			primary_action_label: __("Create"),
		});
		d.show();
	} else {
		frappe.model.open_mapped_doc({
			method: "erpnext.crm.doctype.lead.lead.make_opportunity",
			frm: frm,
		});
	}
}


function fetch_geolocation(frm) {
	
		if (!navigator.geolocation) {
			frappe.msgprint({
				message: __("Geolocation is not supported by your current browser"),
				title: __("Geolocation Error"),
				indicator: "red",
			});
			hide_field(["custom_geolocation"]);
			return;
		}

		frappe.dom.freeze(__("Fetching your geolocation") + "...");

		navigator.geolocation.getCurrentPosition(
			async (position) => {
				frappe.run_serially([
					() => frm.set_value("custom_latitude", position.coords.latitude),
					() => frm.set_value("custom_longitude", position.coords.longitude),
					() => frm.call("set_geolocation"),
					() => frappe.dom.unfreeze(),
				]);
			},

			(error) => {
				frappe.dom.unfreeze();

				let msg = __("Unable to retrieve your location") + "<br><br>";
				if (error) {
					msg += __("ERROR({0}): {1}", [error.code, error.message]);
				}
				frappe.msgprint({
					message: msg,
					title: __("Geolocation Error"),
					indicator: "red",
				});
			},
		);
	}