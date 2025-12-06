from odoo import fields, models, api


class HotelSeason(models.Model):
    _name = 'hotel.season'
    _description = 'Hotel Season'

    name = fields.Char(required=True)
    price = fields.Float()
    start_date = fields.Date(required=True)
    end_date = fields.Date(required=True)



    # def create(self, vals_list):
    #     """
    #     Creates new records for the model.
    #
    #     :param vals_list:
    #     :return:created records
    #     :raise AccessError: if the current user is not allowed to create records of the specified model
    #     :raise ValidationError: if user tries to enter invalid value for a selection field
    #     :raise ValueError: if a field name specified in the create values does not exist.
    #     :raise UserError: if a loop would be created in a hierarchy of objects a result of the operation
    #       (such as setting an object as its own parent)
    #     """
    #
    #     print('===========CREATE================')
    #     # vals_list = False
    #     print(vals_list)
    #     rec = super().create(vals_list)
    #     # print(rec.new_vals_list)
    #     return rec

    # def write(self, vals):
    #     """
    #
    #     Updates all records in ``self`` with the provided values.
    #
    #     :param dict vals: fields to update and the value to set on them
    #     :param vals:
    #     :return: typing.Literal[True]:(boolean)
    #     """
    #
    #     print('===========WRITE============')
    #     print(vals)
    #     rec = super().write(vals)
    #     print(rec)
    #     return rec

    # def default_get(self, fields_list):
    #     """
    #     default_get(fields_list) -> default_values
    #
    #     Return default values for the fields in ``fields_list``. Default
    #     values are determined by the context, user defaults, user fallbacks
    #     and the model itself.
    #
    #     :param fields_list:
    #     :return: a dictionary mapping field names to their corresponding default values,
    #         if they have a default value.
    #     """
    #     print('================DEFAULT_GET===========')
    #     print(fields_list)
    #     rec = super().default_get(fields_list)
    #     print(rec)
    #
    #
    #     # self.browse([13]).flush_model(fnames='name')
    #     # self.browse([12]).write({
    #     #     'name': 'Autik',
    #     #     'start_date': datetime.now()
    #     # })
    #     # new = self.env['hotel.policy'].new({'name': 'jofjfe'})
    #     # new.name = 'new rec'
    #     # new.value = 123
    #     # new.create()
    #     # print(new)
    #     return rec

    # def update(self, values):
    #     """ Update the records in ``self`` with ``values``. """
    #     print('================UPDATE=============')
    #     print(values)
    #     rec = super().update(values)
    #     print(rec)

    # def sorted(self, key=None, reverse=False):
    #     """Return the recordset ``self`` ordered by ``key``.
    #
    #     :param key: either a function of one argument that returns a
    #         comparison key for each record, or a field name, or ``None``, in
    #         which case records are ordered according the default model's order
    #     :type key: callable or str or None
    #     :param bool reverse: if ``True``, return the result in reverse order
    #
    #     .. code-block:: python3
    #
    #         # sort records by name
    #         records.sorted(key=lambda r: r.name)
    #     """

    # def action_sort(self):
    #     # sort = self.sorted(key='name', reverse=False)
    #     # print(sort)
    #     # union = self.env['hotel.season'].browse(21).union(self.browse(21))
    #     # print(union)
    #     # sale = self.env['sale.order.line'].search([], limit=10, offset=40, order='id')
    #     # print(sale)
    #     # union = self.env['hotel.season'].search([]).filtered(lambda rec: rec.name == 'this')
    #     # print(union)
    #     # union = self.env['hotel.season'].search([]).mapped('start_date')
    #     # union = self.env['hotel.season'].search_count([], limit=5)
    #     # print(union)
    #     # self.env.cr.execute("UPDATE hotel_season SET name = 'Autik' WHERE name = 'new_value'")
    #     # self.env['hotel.season'].invalidate_model()
    #     # field = self.modified(fnames=['name'])
    #     # print(field)
    #     read = self.env['hotel.policy'].search([]).read(fields=['name'])
    #     print(read)
    #
    #
    #
    # def flush_model(self, fnames=None):
    #     """ Process the pending computations and database updates on ``self``'s
    #     model.  When the parameter is given, the method guarantees that at least
    #     the given fields are flushed to the database.  More fields can be
    #     flushed, though.
    #
    #     :param fnames: optional iterable of field names to flush
    #     """
    #
    # def flush_recordset(self, fnames=None):
    #     """ Process the pending computations and database updates on the records
    #     ``self``.   When the parameter is given, the method guarantees that at
    #     least the given fields on records ``self`` are flushed to the database.
    #     More fields and records can be flushed, though.
    #
    #     :param fnames: optional iterable of field names to flush
    #     """
    #
    # def filtered_domain(self, domain):
    #     """Return the records in ``self`` satisfying the domain and keeping the same order.
    #
    #     :param domain: :ref:`A search domain <reference/orm/domains>`.
    #     """

    # def read(self, fields=None, load='_classic_read'):
    #     """ read([fields])
    #
    #     Read the requested fields for the records in ``self``, and return their
    #     values as a list of dicts.
    #
    #     :param list fields: field names to return (default is all fields)
    #     :param str load: loading mode, currently the only option is to set to
    #         ``None`` to avoid loading the `display_name` of m2o fields
    #     :return: a list of dictionaries mapping field names to their values,
    #              with one dictionary per record
    #     :rtype: list
    #     :raise AccessError: if user is not allowed to access requested information
    #     :raise ValueError: if a requested field does not exist
    #
    #     This is a high-level method that is not supposed to be overridden. In
    #     order to modify how fields are read from database, see methods
    #     :meth:`_fetch_query` and :meth:`_read_format`.
    #     """
