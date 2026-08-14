from odoo import api, models


class AccountPayment(models.Model):
    _inherit = "account.payment"

    @api.depends("currency_id", "company_currency_id")
    def _compute_accounting_rate_inverted(self):
        """Override: en este negocio siempre queremos que el usuario cargue
        la tasa como '1 Moneda Pago = X Moneda Empresa', sin importar cuál
        moneda sea la 'fuerte' según la cotización del día."""
        for rec in self:
            rec.accounting_rate_inverted = bool(
                rec.currency_id and rec.currency_id != rec.company_currency_id
            )