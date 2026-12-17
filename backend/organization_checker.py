
import json
from pathlib import Path
from urllib.parse import urlsplit


BASE_DIR = Path(__file__).resolve().parent.parent
ORGANIZATIONS_FILE = BASE_DIR / "data" / "organizations.json"


def load_organizations():
    """Load verified organization reference data."""

    try:
        with open(ORGANIZATIONS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            return []

        return data

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def normalize_domain(domain):
    """Normalize a domain or URL into a hostname."""

    if not isinstance(domain, str) or not domain.strip():
        return None

    domain = domain.strip()

    try:
        if "://" not in domain:
            domain = "https://" + domain

        parsed = urlsplit(domain)

        if parsed.username or parsed.password:
            return None

        hostname = parsed.hostname

        if not hostname:
            return None

        hostname = hostname.lower().rstrip(".")

        if len(hostname) > 253:
            return None

        labels = hostname.split(".")

        if len(labels) < 2:
            return None

        for label in labels:
            if (
                not label
                or len(label) > 63
                or label.startswith("-")
                or label.endswith("-")
                or not all(
                    char.isalnum() or char == "-"
                    for char in label
                )
            ):
                return None

        return hostname

    except ValueError:
        return None


def domain_matches(provided_domain, official_domains):
    """Check exact domain or legitimate subdomain match."""

    provided = normalize_domain(provided_domain)

    if not provided:
        return False

    for official_domain in official_domains:
        official = normalize_domain(official_domain)

        if not official:
            continue

        if provided == official:
            return True

        if provided.endswith("." + official):
            return True

    return False


def check_organization(organization_name, provided_domain):
    """Compare an organization with its reference domains."""

    if not isinstance(organization_name, str):
        return {
            "status": "insufficient_information",
            "message": "A valid organization name is required."
        }

    organization_name = organization_name.strip()

    if not organization_name:
        return {
            "status": "insufficient_information",
            "message": "Organization name is missing."
        }

    provided = normalize_domain(provided_domain)

    if not provided:
        return {
            "status": "insufficient_information",
            "message": "A valid domain is required."
        }

    organizations = load_organizations()

    organization = next(
        (
            item for item in organizations
            if isinstance(item, dict)
            and item.get("name", "").strip().casefold()
            == organization_name.casefold()
        ),
        None
    )

    if organization is None:
        return {
            "status": "unknown_organization",
            "organization": organization_name,
            "provided_domain": provided,
            "message": (
                "This organization is not currently available "
                "in our reference database."
            )
        }

    official_domains = organization.get("official_domains", [])

    if not isinstance(official_domains, list):
        official_domains = []

    matched = domain_matches(provided, official_domains)

    return {
        "status": (
            "verified_match" if matched else "domain_mismatch"
        ),
        "organization": organization_name,
        "provided_domain": provided,
        "official_domains": official_domains,
        "source": organization.get("source"),
        "last_reviewed": organization.get("last_reviewed"),
        "message": (
            "The submitted domain matches a reference domain."
            if matched
            else "The submitted domain does not match the reference domains."
        )
    }
