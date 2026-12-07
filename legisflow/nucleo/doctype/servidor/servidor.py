# Copyright (c) 2026, Filipe Gomes and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class Servidor(Document):
	# (mantenha aqui o bloco auto-generated types)

	def validate(self):
		self.matricula = (self.matricula or "").strip().upper()
		if not self.matricula:
			frappe.throw(_("Informe a matrícula do servidor."))
