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