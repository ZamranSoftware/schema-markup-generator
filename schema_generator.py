#!/usr/bin/env python3
"""Generate JSON-LD schema markup for common SEO use cases."""

import json
import argparse


TEMPLATES = {
    "localbusiness": {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "",
        "description": "",
        "url": "",
        "telephone": "",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "",
            "addressLocality": "",
            "postalCode": "",
            "addressCountry": "",
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": "",
            "longitude": "",
        },
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                "opens": "09:00",
                "closes": "17:00",
            }
        ],
    },
    "article": {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "",
        "description": "",
        "author": {
            "@type": "Person",
            "name": "",
        },
        "publisher": {
            "@type": "Organization",
            "name": "",
            "logo": {
                "@type": "ImageObject",
                "url": "",
            },
        },
        "datePublished": "",
        "dateModified": "",
        "mainEntityOfPage": {
            "@type": "WebPage",
            "@id": "",
        },
    },
    "faq": {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": "Your question here?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Your answer here.",
                },
            }
        ],
    },
    "product": {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": "",
        "description": "",
        "brand": {
            "@type": "Brand",
            "name": "",
        },
        "offers": {
            "@type": "Offer",
            "price": "",
            "priceCurrency": "EUR",
            "availability": "https://schema.org/InStock",
            "url": "",
        },
    },
    "service": {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": "",
        "description": "",
        "provider": {
            "@type": "Organization",
            "name": "",
            "url": "",
        },
        "areaServed": {
            "@type": "Place",
            "name": "",
        },
        "serviceType": "",
    },
    "breadcrumb": {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": 1,
                "name": "Home",
                "item": "https://example.com/",
            },
            {
                "@type": "ListItem",
                "position": 2,
                "name": "Category",
                "item": "https://example.com/category/",
            },
        ],
    },
}


def fill_template(template: dict, values: dict) -> dict:
    result = json.loads(json.dumps(template))

    for key, value in values.items():
        keys = key.split(".")
        obj = result
        for k in keys[:-1]:
            if k in obj:
                obj = obj[k]
        if keys[-1] in obj:
            obj[keys[-1]] = value

    return result


def generate_script_tag(schema: dict) -> str:
    json_str = json.dumps(schema, indent=2, ensure_ascii=False)
    return f'<script type="application/ld+json">\n{json_str}\n</script>'


def main():
    parser = argparse.ArgumentParser(description="Generate JSON-LD schema markup")
    parser.add_argument(
        "type",
        choices=list(TEMPLATES.keys()),
        help="Schema type to generate",
    )
    parser.add_argument(
        "-s", "--set",
        action="append",
        metavar="KEY=VALUE",
        help="Set a field value (e.g. -s name='My Business' -s 'address.addressLocality=Berlin')",
    )
    parser.add_argument("--html", action="store_true", help="Wrap in <script> tag")
    parser.add_argument("-o", "--output", help="Save to file")
    args = parser.parse_args()

    template = TEMPLATES[args.type]

    values = {}
    if args.set:
        for item in args.set:
            if "=" in item:
                k, v = item.split("=", 1)
                values[k] = v

    schema = fill_template(template, values) if values else template

    if args.html:
        output = generate_script_tag(schema)
    else:
        output = json.dumps(schema, indent=2, ensure_ascii=False)

    print(output)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"\nSaved to {args.output}")


if __name__ == "__main__":
    main()
