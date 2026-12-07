# Copyright (c) 2026, Filipe Gomes and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import getdate


class Legislatura(Document):
	# (mantenha aqui o bloco auto-generated types)

	def validate(self):
		if getdate(self.data_fim) <= getdate(self.data_inicio):
			frappe.throw(_("A data de fim deve ser posterior à data de início."))

		self.titulo = _("{0}ª Legislatura").format(self.numero)

		if self.atual:
			outra = frappe.db.get_value(
				"Legislatura", {"atual": 1, "name": ("!=", self.name or "")}, "titulo"
			)
			if outra:
				frappe.throw(
					_("A {0} já está marcada como atual. Desmarque-a antes de marcar esta.").format(outra)
				)
