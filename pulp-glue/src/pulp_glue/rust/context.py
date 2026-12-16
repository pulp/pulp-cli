import typing as t

from pulp_glue.common.context import (
    PluginRequirement,
    PulpContentContext,
    PulpDistributionContext,
    PulpEntityContext,
    PulpRemoteContext,
    PulpRepositoryContext,
    PulpRepositoryVersionContext,
)
from pulp_glue.common.exceptions import PulpException
from pulp_glue.common.i18n import get_translation

translation = get_translation(__package__)
_ = translation.gettext


class PulpRustCargoTokenContext(PulpEntityContext):
    ENTITY = _("cargo token")
    ENTITIES = _("cargo tokens")
    HREF = "rust_rust_cargo_token_href"
    ID_PREFIX = "cargo_tokens"
    NEEDS_PLUGINS = [PluginRequirement("rust")]

    def delete(self, non_blocking: bool = False) -> t.Any:
        if self.pulp_ctx.fake_mode:
            return super().delete(non_blocking=non_blocking)

        href = self._entity_lookup.get("pulp_href")
        if href is None:
            name = self._entity_lookup.get("name")
            if name is None:
                return super().delete(non_blocking=non_blocking)

            matches = [
                token
                for token in self.list(limit=0, offset=0, parameters={})
                if token["name"] == name
            ]
            if not matches:
                raise PulpException(_("No cargo token named '{name}' exists.").format(name=name))
            if len(matches) > 1:
                raise PulpException(
                    _("Multiple cargo tokens are named '{name}'; use --href instead.").format(
                        name=name
                    )
                )
            href = matches[0]["pulp_href"]

        result = self.call("delete", parameters={self.HREF: href}, non_blocking=non_blocking)
        self.entity = None
        return result


class PulpRustPackageContext(PulpContentContext):
    PLUGIN = "rust"
    RESOURCE_TYPE = "packages"
    ENTITY = _("rust package")
    ENTITIES = _("rust packages")
    HREF = "rust_rust_package_content_href"
    ID_PREFIX = "content_rust_packages"
    NEEDS_PLUGINS = [PluginRequirement("rust")]


class PulpRustDistributionContext(PulpDistributionContext):
    PLUGIN = "rust"
    RESOURCE_TYPE = "rust"
    ENTITY = _("rust distribution")
    ENTITIES = _("rust distributions")
    HREF = "rust_rust_distribution_href"
    ID_PREFIX = "distributions_rust_rust"
    NEEDS_PLUGINS = [PluginRequirement("rust")]
    CAPABILITIES = {"roles": []}


class PulpRustRemoteContext(PulpRemoteContext):
    PLUGIN = "rust"
    RESOURCE_TYPE = "rust"
    ENTITY = _("rust remote")
    ENTITIES = _("rust remotes")
    HREF = "rust_rust_remote_href"
    ID_PREFIX = "remotes_rust_rust"
    NEEDS_PLUGINS = [PluginRequirement("rust")]


class PulpRustRepositoryVersionContext(PulpRepositoryVersionContext):
    HREF = "rust_rust_repository_version_href"
    ID_PREFIX = "repositories_rust_rust_versions"
    NEEDS_PLUGINS = [PluginRequirement("rust")]


class PulpRustRepositoryContext(PulpRepositoryContext):
    PLUGIN = "rust"
    RESOURCE_TYPE = "rust"
    HREF = "rust_rust_repository_href"
    ENTITY = _("rust repository")
    ENTITIES = _("rust repositories")
    ID_PREFIX = "repositories_rust_rust"
    VERSION_CONTEXT = PulpRustRepositoryVersionContext
    CAPABILITIES = {}
    NULLABLES = PulpRepositoryContext.NULLABLES | {"remote"}
    NEEDS_PLUGINS = [PluginRequirement("rust")]
