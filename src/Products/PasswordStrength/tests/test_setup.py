# -*- coding: utf-8 -*-
"""Setup/installation tests for this package."""
from Products.PasswordStrength.testing import INTEGRATION_TESTING
from Products.CMFPlone.utils import get_installer

import unittest


class TestInstall(unittest.TestCase):
    """Test installation of collective.contact.plonegroup into Plone."""
    layer = INTEGRATION_TESTING

    def setUp(self):
        super(TestInstall, self).setUp()
        self.portal = self.layer['portal']
        self.installer = get_installer(self.portal, self.layer['request'])
        self.acl = self.portal.acl_users
        self.setup = self.portal.portal_setup

    def test_product_installed(self):
        self.assertTrue(self.installer.is_product_installed('PasswordStrength'))
        auth_plugins = self.acl.plugins.getAllPlugins(plugin_type='IValidationPlugin')
        self.assertEqual(auth_plugins['active'], ('password_strength_plugin', ))

    def test_uninstall(self):
        self.installer.uninstall_product('PasswordStrength')
        self.assertFalse(self.installer.is_product_installed('PasswordStrength'))
        self.setup.runAllImportStepsFromProfile('profile-Products.PasswordStrength:uninstall')
        auth_plugins = self.acl.plugins.getAllPlugins(plugin_type='IValidationPlugin')
        self.assertEqual(auth_plugins['active'], ('password_policy', ))
