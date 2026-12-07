from odoo import http
from odoo.http import request
from werkzeug.utils import redirect  # Import redirect

class BarcodeSearchController(http.Controller):

    # Update the route to accept a barcode as a URL parameter
    @http.route('/web/barcode_search/barcode/<string:barcode>', type='http', auth='user', methods=['GET'])
    def barcode_search(self, barcode):
        # Search for the record using the barcode
        record = request.env['event.voucher'].search([('barcode', '=', barcode)], limit=1)

        if record:
            # Redirect to the form view of the found record
            return redirect('/web#id=%s&model=event.voucher&view_type=form' % record.id)
        else:
            return "Record not found"

class CustomAccessErrorController(http.Controller):

    @http.route(['/access_denied'], type='http', auth="public")
    def access_denied(self, **kwargs):
        if not request.session.uid:
            # If the user is not logged in, redirect to the login page
            return request.redirect('/web/login')
        # Logged-in user without the required rights: explicit 403 response
        return request.make_response(
            "<h1>Access Denied</h1>"
            "<p>You do not have permission to access this page.</p>"
            "<p><a href='/odoo'>Back to Odoo</a></p>",
            headers=[('Content-Type', 'text/html; charset=utf-8')],
            status=403,
        )
