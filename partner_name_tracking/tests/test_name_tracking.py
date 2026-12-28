from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNameTracking(TransactionCase):

    def _tracked(self, partner):
        field = self.env['ir.model.fields']._get('res.partner', 'name')
        return self.env['mail.tracking.value'].search([
            ('field_id', '=', field.id), ('mail_message_id.model', '=', 'res.partner'),
            ('mail_message_id.res_id', '=', partner.id)])

    def _new(self, name):
        # Odoo folds the tracking of a record created in the same transaction into its creation message:
        # finish the create first, like an existing contact.
        partner = self.env['res.partner'].create({'name': name})
        self.env.flush_all(); self.env.cr.precommit.run()
        return partner

    def test_field_is_tracked(self):
        self.assertTrue(self.env['res.partner']._fields['name'].tracking)

    def test_rename_tracks_old_and_new(self):
        p = self._new('Old Name')
        self.assertFalse(self._tracked(p), 'create logs no rename')
        p.write({'name': 'New <b>Name</b>'})
        self.env.flush_all(); self.env.cr.precommit.run()  # tracking is written at commit time
        t = self._tracked(p)
        self.assertEqual(len(t), 1)
        self.assertEqual(t.old_value_char, 'Old Name')
        self.assertEqual(t.new_value_char, 'New <b>Name</b>')

    def test_same_name_or_other_field_tracks_nothing(self):
        p = self._new('Same')
        p.write({'name': 'Same'})
        p.write({'phone': '0910000000'})
        self.env.flush_all(); self.env.cr.precommit.run()  # tracking is written at commit time
        self.assertFalse(self._tracked(p))

    def test_several_records_each_tracked(self):
        a = self._new('A1')
        b = self._new('B1')
        (a | b).write({'name': 'Both'})
        self.env.flush_all(); self.env.cr.precommit.run()  # tracking is written at commit time
        self.assertEqual(self._tracked(a).old_value_char, 'A1')
        self.assertEqual(self._tracked(b).old_value_char, 'B1')
