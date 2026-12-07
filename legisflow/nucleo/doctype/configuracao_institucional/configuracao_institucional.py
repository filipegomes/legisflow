# Copyright (c) 2026, Filipe Gomes and contributors
# For license information, please see license.txt

import re

import frappe
from frappe import _
from frappe.model.document import Document

SIGLA_CAMARA = re.compile(r"^[A-Z0-9]{2,10}$")


class ConfiguracaoInstitucional(Document):
	def validate(self):
		self.sigla_camara = (self.sigla_camara or "").strip().upper()
		self.uf = (self.uf or "").strip().upper()

		if not SIGLA_CAMARA.match(self.sigla_camara):
			frappe.throw(
				_("A sigla da Câmara deve ter de 2 a 10 letras maiúsculas sem acento ou números. Ex.: CMJG")
			)

		if len(self.uf) != 2 or not self.uf.isalpha():
			frappe.throw(_("Informe a UF com duas letras. Ex.: PE"))


def get_sigla_camara() -> str:
	"""Sigla da Câmara usada na numeração de ofícios (ex.: GP-CMJG)."""
	sigla = frappe.db.get_single_value("Configuracao Institucional", "sigla_camara")
	if not sigla:
		frappe.throw(_("Configure a sigla da Câmara em Configuração Institucional."))
	return sigla
