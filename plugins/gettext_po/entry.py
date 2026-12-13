from autolingua2.plugins.api import PluginContext, PluginContribution

from .format import GettextPoAdapter, GettextPoExporter


def register(context: PluginContext) -> None:
    context.register(PluginContribution(
        id="gettext_po", parser=GettextPoAdapter(), exporters=[GettextPoExporter()],
    ))
