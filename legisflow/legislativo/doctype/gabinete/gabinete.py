# Copyright (c) 2026, Filipe Gomes and contributors
# For license information, please see license.txt

import re

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import cint, getdate

SIGLA_GABINETE = re.compile(r"^[A-Z0-9]+(-[A-Z0-9]+)*$")
CHEFE = "Chefe de Gabinete"



class Gabinete(Document):
	# (mantenha aqui o bloco auto-generated types)

	def validate(self):
		self.sigla = (self.sigla or "").strip().upper()
		self.validate_sigla()
		self.validate_sala()
		self.validate_membros()

	def validate_sigla(self):
		if not SIGLA_GABINETE.match(self.sigla):
			frappe.throw(
				_("A sigla do gabinete aceita letras maiúsculas sem acento, números e hífens. Ex.: GAB-JPV")
			)

	def validate_sala(self):
		sala = cint(self.sala)
		if sala <= 0:
			frappe.throw(_("Informe o número da sala do gabinete."))

		self.sigla_sala = f"GAB-{sala:02d}"

		if not self.ativo:
			return

		outro = frappe.db.get_value(
			"Gabinete",
			{"sala": sala, "ativo": 1, "name": ("!=", self.name or "")},
			"sigla",
		)
		if outro:
			frappe.throw(_("A sala {0} já está ocupada pelo gabinete ativo {1}.").format(sala, outro))

	def validate_membros(self):
		usuarios_ativos = set()
		chefes_ativos = 0

		for membro in self.membros:
			servidor = frappe.db.get_value(
				"Servidor", membro.servidor, ["usuario", "matricula", "ativo"], as_dict=True
			)
			membro.usuario = servidor.usuario
			membro.matricula = servidor.matricula

			if membro.data_fim and getdate(membro.data_fim) < getdate(membro.data_inicio):
				frappe.throw(_("Linha {0}: a data de fim é anterior à data de início.").format(membro.idx))

			if not membro.ativo:
				continue

			if not servidor.ativo:
				frappe.throw(_("Linha {0}: o servidor {1} está inativo.").format(membro.idx, membro.matricula))

			if not membro.usuario:
				frappe.throw(
					_("Linha {0}: o servidor {1} não tem usuário do sistema vinculado.").format(
						membro.idx, membro.matricula
					)
				)

			if membro.usuario in usuarios_ativos:
				frappe.throw(_("Linha {0}: o servidor {1} já está neste gabinete.").format(membro.idx, membro.matricula))
			usuarios_ativos.add(membro.usuario)

			if membro.funcao == CHEFE:
				chefes_ativos += 1

			self.validate_usuario_em_outro_gabinete(membro)

		if chefes_ativos > 1:
			frappe.throw(_("O gabinete só pode ter um Chefe de Gabinete ativo."))

		
	def validate_usuario_em_outro_gabinete(self, membro):
		outro = frappe.db.get_value(
			"Membro do Gabinete",
			{
				"usuario": membro.usuario,
				"ativo": 1,
				"parenttype": "Gabinete",
				"parent": ("!=", self.name or ""),
			},
			"parent",
		)
		if outro:
			sigla = frappe.db.get_value("Gabinete", outro, "sigla")
			frappe.throw(
				_("Linha {0}: o usuário {1} já é membro ativo do gabinete {2}.").format(
					membro.idx, membro.usuario, sigla
				)
			)