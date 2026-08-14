from odoo import api, models
import logging

_logger = logging.getLogger(__name__)
class AccountPayment(models.Model):
    _inherit = "account.payment"

    @api.depends("currency_id", "counterpart_currency_id")
    def _compute_counterpart_rate_inverted(self):
        """Override: siempre mostrar '1 Moneda Pago = X Moneda Contrapartida',
        sin importar cuál moneda sea la 'fuerte' según la cotización del día."""
        for rec in self:
            _logger.info("Overwriting counterpart rate inverted!")
            rec.counterpart_rate_inverted = True
            _logger.info( rec.counterpart_rate_inverted)

    @api.onchange("user_counterpart_rate")
    def _inverse_user_counterpart_rate(self):
        for rec in self:
            if not rec.user_counterpart_rate:
                continue

            # Guardamos el importe que representa la deuda/cancelación
            # en la moneda de contrapartida.
            counterpart_amount = rec.counterpart_currency_amount

            # user_counterpart_rate es la cotización mostrada al usuario:
            #   1 B1 = X A
            #
            # counterpart_rate es:
            #   1 A = X B1
            #
            rec.counterpart_rate = 1.0 / rec.user_counterpart_rate

            # La moneda de contrapartida se mantiene fija.
            # Recalculamos el amount en moneda A.
            if rec.counterpart_currency_id != rec.currency_id:
                rec.amount = (
                    counterpart_amount / rec.counterpart_rate
                    if rec.counterpart_rate
                    else 0.0
                )
            else:
                rec.amount = counterpart_amount

            # Si B1 == C, mantener sincronizado accounting_rate.
            if rec.counterpart_currency_id == rec.company_currency_id:
                rec.accounting_rate = (
                    1.0 / rec.counterpart_rate
                    if rec.counterpart_rate
                    else 1.0
                )