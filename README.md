# Schema Markup Generator

A zero-dependency Python CLI tool that generates ready-to-use JSON-LD structured data for SEO. Supports LocalBusiness, Article, FAQ, Product, Service, and Breadcrumb schemas.

## Features

- 6 schema types: LocalBusiness, Article, FAQ, Product, Service, Breadcrumb
- Set field values directly from CLI
- Nested field support with dot notation
- HTML `<script>` tag output for easy embedding
- No external dependencies

## Usage

```bash
# Generate a LocalBusiness schema
python schema_generator.py localbusiness \
  -s "name=My Restaurant" \
  -s "address.addressLocality=Berlin" \
  -s "address.addressCountry=DE" \
  -s "telephone=+49 30 1234567"

# Generate FAQ schema with HTML wrapper
python schema_generator.py faq --html

# Generate Article schema and save to file
python schema_generator.py article \
  -s "headline=My SEO Guide" \
  -s "author.name=Taygun Uzunay" \
  -o schema.json

# List available types
python schema_generator.py --help
```

## Supported Types

| Type | Use Case |
|------|----------|
| `localbusiness` | Local businesses, restaurants, shops |
| `article` | Blog posts, news articles |
| `faq` | FAQ sections on pages |
| `product` | E-commerce product pages |
| `service` | Service pages |
| `breadcrumb` | Breadcrumb navigation |

## Example Output

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "My Restaurant",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Berlin",
    "addressCountry": "DE"
  }
}
```

## License

MIT
