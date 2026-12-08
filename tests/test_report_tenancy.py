import ast
import pathlib
import types
import unittest
from unittest.mock import Mock


class ReportTenancyTests(unittest.TestCase):
    def test_shared_search_uses_report_tenancy(self):
        path = pathlib.Path(__file__).parents[1] / 'scripts' / 'cis_reports.py'
        tree = ast.parse(path.read_text())
        cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == 'CIS_Report')
        method = next(node for node in cls.body if isinstance(node, ast.FunctionDef)
                      and node.name == '__search_resource_in_region')
        module = ast.fix_missing_locations(ast.Module(body=[ast.ClassDef(
            name='CIS_Report', bases=[], keywords=[], body=[method], decorator_list=[])], type_ignores=[]))
        paginate = Mock(return_value=types.SimpleNamespace(data=['resource']))
        oci = types.SimpleNamespace(
            pagination=types.SimpleNamespace(list_call_get_all_results=paginate),
            resource_search=types.SimpleNamespace(models=types.SimpleNamespace(
                StructuredSearchDetails=lambda **kwargs: types.SimpleNamespace(**kwargs))))
        namespace = {'oci': oci}
        exec(compile(module, str(path), 'exec'), namespace)
        report = object.__new__(namespace['CIS_Report'])
        report._CIS_Report__tenancy = types.SimpleNamespace(id='destination-tenancy')
        report._CIS_Report__managed_paas_compartment_id = 'managed-paas'
        client = Mock()

        result = report._CIS_Report__search_resource_in_region('VCN', {'search_client': client})

        self.assertEqual(result, ['resource'])
        self.assertEqual(paginate.call_args.args, (client.search_resources,))
        self.assertEqual(paginate.call_args.kwargs['tenant_id'], 'destination-tenancy')
        self.assertIn('query VCN resources', paginate.call_args.kwargs['search_details'].query)


if __name__ == '__main__':
    unittest.main()
