# Documentation claim audit

Static, offline inspection of documentation and Python source for Russian tax identifier claims. Findings are heuristics and require human review.

```
inn-validation-claim-audit
documented-inn-validation-claim-false
documented-no-inn-validation-claim-false
```

## Usage

```sh
inn-validation-claim-audit audit . --json
python3 -m inn_validation_claim_audit --version
```

Use `--ignore` repeatedly to exclude path prefixes. Findings return exit status 2 at the selected threshold; errors return 1.

## Differentiation

checking whether input is checked at all (the generic validation family)
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
checking whether a version string is a well-formed semantic version (the semver-validation family)
checking whether a hardware address string is well-formed (the MAC-address-validation family)
checking whether a business identifier code string is well-formed (the BIC-validation family)
checking whether a cron-expression string is well-formed (the cron-expression-validation family)
turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
checking whether anything runs on a schedule (the scheduled-execution family)
checking whether a date string is well-formed (the date-validation family)
checking whether a call times out (the timeout family)
checking whether a payment is processed (the payment-processing family)
reading a card number out of a document (the credit-card-extraction family)
checking whether a user is authenticated (the auth family)
hashing a password (the password-hashing family)
generating a password (the password-generation family)
encrypting a PDF (the PDF-encryption family)
sending an email (the email-sending family)
sending a text message (the SMS-sending family)
reading data out of a document (the document-extraction family)
scanning a barcode (the barcode-scanning family)
checking whether a password is strong (the password-strength family)
checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
checking whether a domain name is well-formed (the domain-validation family)
checking whether a web address is well-formed (the URL-validation family)
checking whether an IP address is well-formed (the IP-validation family)
parsing JSON (the JSON-parsing family)
matching a regular expression (the regex family)
parsing a URL (the URL-parsing family)
fetching a URL (the URL-fetching family)
resolving a domain name (the DNS family)
generating a barcode (the barcode-generation family)
reading an account number out of a document (the account-extraction family)
reading a vehicle identification number out of a document (the VIN-extraction family)
decoding a vehicle identification number (the VIN-decoding family)
looking up a vehicle identification number's history (the VIN-history-lookup family)
checking whether a hex color string is well-formed (the hex-color-validation family)
checking whether a chemical registry number string is well-formed (the CASRN-validation family)
checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an INN)
checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an INN)
looking up a securities identifier's record (the ISIN-record-query family)
reading a securities identifier out of a document (the ISIN-extraction family)
checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an INN)
checking whether a device identifier string is well-formed (the IMEI-validation family)
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
checking whether a music number string is well-formed (the ISMN-validation family)
checking whether an audiovisual number string is well-formed (the ISAN-validation family)
checking whether a release identifier string is well-formed (the GRid-validation family)
checking whether a serial number string is well-formed (the generic-serial-number family)
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
looking up a financial instrument identifier's record (the FIGI-record-query family)
reading a financial instrument identifier out of a document (the FIGI-extraction family)
checking whether a recording code string is well-formed (the ISRC-validation family)
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
checking whether a Tron address string is well-formed (the Tron-address-validation family)
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
checking whether a private key string is well-formed (the private-key-validation family)
looking up a balance or transactions on a block explorer (the block-explorer family)
generating an address (the address-generation family)
reading an address out of a document (the address-extraction family)
confirming receipt of a payment (the payment-receipt family)
reading a spreadsheet (the spreadsheet-reading family)
generating a spreadsheet (the spreadsheet-generation family)
reading a Word document (the Word-reading family)
generating a Word document (the Word-generation family)
reading a presentation (the presentation-reading family)
generating a presentation (the presentation-generation family)
extracting text from a PDF (the PDF-extraction family)
generating a PDF (the PDF-generation family)
merging PDFs (the PDF-merging family)
splitting a PDF (the PDF-splitting family)
rotating a PDF (the PDF-rotation family)
filling a PDF form (the PDF-form-filling family)
watermarking a PDF (the PDF-watermarking family)
redacting a PDF (the PDF-redaction family)
compressing a PDF (the PDF-compression family)
annotating a PDF (the PDF-annotation family)
checking whether a container number string is well-formed (the container-number-validation family)
checking whether a ship number string is well-formed (the IMO-validation family)
checking whether a subscriber identity string is well-formed (the IMSI-validation family)
checking whether a tax identifier string is well-formed (the VATIN-validation family)
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
checking whether a classification string is well-formed (the classification-validation family)
checking whether a six-character classification string is well-formed (the CFI-validation family)
checking whether a string is a well-formed digital object identifier string (the doi family)
checking whether a string is a well-formed handle-system string (the handle family)
checking whether a string is a well-formed archival resource key (the ark family)
checking whether a string is a well-formed preprint identifier string (the arxiv family)
checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit INN without judging anything about it)
checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
checking whether a string is a well-formed researcher identifier string (the orcid family)
checking whether a serial number passes the ISSN check digit (the issn family)
checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
checking whether a URL is well-formed (the url family)
checking whether a string is a well-formed ror string (the ror family)
checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
checking whether a string is a well-formed wikidata identifier string (the wikidata family)
checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd matches the whole 10-digit INN and only a 10-digit prefix of a 12-digit INN, never the whole 12-digit string)
checking whether a string is a well-formed software-heritage string (the swh family)
checking whether a string is a well-formed openalex identifier string (the openalex family)
checking whether a string is a well-formed name identifier string (the isni family)
checking whether a library identifier string is well-formed (the isil family)
checking whether a string is a well-formed text-content string (the istc family)
checking whether a string is a well-formed science-resource string (the cstr family)
checking whether a string is a well-formed research-resource string (the rrid family)
checking whether a string is a well-formed uniform resource name string (the urn family)
checking whether a string is a well-formed life science identifier string (the lsid family)
checking whether a string is a well-formed ads bibliographic code string (the ads family)
checking whether a string is a well-formed ascl identifier string (the ascl family)
checking whether a string is a well-formed sha-1 digest string (the sha1 family)
checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
checking whether a barcode number string is well-formed (the ean family)
checking whether a barcode number string is well-formed (the gtin family)
checking whether a card number is well-formed (the credit-card family)
checking whether an email address is well-formed (the email family)
checking whether a phone number is well-formed (the phone family)
checking whether a universally unique identifier string is well-formed (the uuid family)
checking whether a string is a well-formed six-letter classification string (the cfi family)
checking whether a creditor-reference string is well-formed (the creditor-reference family)
reading a classification string out of a document (the classification-code-extraction family)
looking a string up by its classification code (the classification-code-lookup family)
assigning a new classification code to a string (the classification-code-assignment family)
checking whether a string is a well-formed hal identifier string (the hal family)
checking whether a currency code string is well-formed (the currency-code-validation family)
checking whether a string is a well-formed UniProt accession string (the uniprot family)
checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Russian tax-number check is not Luhn at all, it is a weighted mod-11 check, and neither well-formed number passes a Luhn check)
checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about an INN; vetoed in R321 as a thin duplicate of SIREN)
checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about an INN)
checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from an INN)
checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about an INN)
checking whether a legal entity identifier string is well-formed (the LEI-validation family)
checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about an INN)
checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-digit identifier with a different check-digit algorithm at a different length, and judging one says nothing about an INN on its own; NOT vetoed — a legitimate later-round candidate)
checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
checking whether a Mexican personal identifier string is well-formed (the CURP-validation family — a CURP is an 18-character identifier, a different alphabet and a different check, and judging one says nothing about an INN)
checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
checking whether a 9-digit Australian company number string is well-formed (the ACN-validation family — an ACN is a 9-digit identifier with a single mod-10 weighted check digit at the END, and judging one says nothing about an INN; ACN shipped in R335)
checking whether an 11-digit Australian business number string is well-formed (the ABN-validation family — an ABN is an 11-digit identifier with two mod-89 check digits at the FRONT, and judging one says nothing about an INN; the ABN family shipped in R334)
checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN is a 9-digit identifier with a different weighted check, and judging one says nothing about an INN)
checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two mod-11 check digits at the END, a different length and a different check from an INN; the CPF family is R322)
checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT is an 8- or 9-character identifier with a mod-11 check digit that can be the letter K, a different length and a different check from an INN; the RUT family shipped in R336)
checking whether a Chilean national identification number string is well-formed (the RUN-validation family — the RUN is the same number as the RUT under another name, and stdnum.cl.run IS stdnum.cl.rut, so a standalone RUN family would re-audit the same route under a new name by the R240 precedent)
naming a Dutch bank (the ABN-AMRO family — ABN AMRO is a bank whose name collides with the letters ABN; a bank name is not an identifier, and naming one says nothing about an INN)
checking whether a Chinese resident identity card number string is well-formed (the Chinese-resident-identity-card-validation family — a Chinese ID card is also 18 characters, but its first 17 characters must all be digits and its check character is a digit or X computed by an ISO 7064 mod-11-2 check, a different alphabet and a different check from an INN)
checking whether a Chinese organisation code string is well-formed on its own (the Chinese-organisation-code family — the organisation code is characters 9–17 of a USCC, a component with no check digit of its own, not a standalone identifier judgement)
checking whether a Chinese VAT number string is well-formed (the Chinese-VAT-validation family — the Chinese VAT number is the same number as the Chinese tax number under another name, and stdnum.cn.vat IS stdnum.cn.uscc, so a standalone Chinese VAT family would re-audit the same route under a new name by the R240 precedent)
checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC is an 18-character identifier with a weighted mod-31 check digit, a different length and a different check from an INN; the USCC family shipped in R337)
checking whether a 15-character Indian tax identifier string is well-formed (the GSTIN-validation family — a GSTIN is a 15-character identifier with a different check, a different length from an INN; stdnum.in_.vat IS stdnum.in_.gstin, so a vat-named call judges a GSTIN, never an INN)
checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar is a 12-digit identifier with a Verhoeff check digit, a different length and a different check from an INN; the Aadhaar family shipped in R338)
checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN is a 10-digit identifier with a single check digit, issued to businesses, a different length and a different check from an INN — though the 10-digit INN form shares the VKN length, the check differs; stdnum.tr.vat IS stdnum.tr.vkn, so a vat-named call judges a VKN, never an INN)
checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik is an 11-digit identifier with two weighted mod-10 check digits at the end and a first digit that is never 0, a different length and a different check from an INN; the TC Kimlik family shipped in R339)
checking whether a Russian company registration number string is well-formed (the OGRN-validation family — an OGRN is a 13- or 15-digit identifier with a different check, a different length from an INN; a later-round candidate from the country-ID vein)
checking whether an 11-digit Croatian personal identifier string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with a mod-11 check, a different length from an INN; a later-round candidate from the country-ID vein)
checking whether an 11-digit Norwegian birth number string is well-formed (the fodselsnummer-validation family — a Norwegian birth number is an 11-digit date-based identifier with two check digits, a different length from an INN; a later-round candidate from the country-ID vein)
checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR number is an 8-digit identifier with a mod-11 check, a different length from an INN; a later-round candidate from the country-ID vein)
checking whether an 11-digit German tax identification number string is well-formed (the IdNr-validation family — a German tax ID is an 11-digit identifier with a different check, a different length from an INN; a later-round candidate from the country-ID vein)
checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a Finnish personal identity code is an 11-character date-based identifier with a mod-31 check character, a different shape from an INN; a later-round candidate from the country-ID vein)
checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a Korean resident registration number is a 13-digit date-based identifier with a different check, a different length from an INN; a later-round candidate from the country-ID vein)
checking whether an 8-digit Ukrainian company identifier string is well-formed (the EDRPOU-validation family — an EDRPOU code is an 8-digit identifier with a different check, a different length from an INN; a later-round candidate from the country-ID vein)
checking whether an 11-digit Argentine tax identifier string is well-formed (the CUIT-validation family — a CUIT is an 11-digit identifier with a different check, a different length from an INN; a later-round candidate from the country-ID vein)
looking up a taxpayer's record by their tax number over the network (the taxpayer-record-lookup family — a registry query says the number belongs to that taxpayer, not whether the string itself is well-formed, and it needs the network)
looking a person up by their INN (the record-lookup family)
reading an INN out of text or a document (the extraction family)
generating an INN (the generation family)


## Limitations

```
validate inn
```

The bare wording above is deliberately a INNVALIDATION phrase: in tool docs it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name a manual step in a runbook ("the wording above before filing"), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn validation
```

The bare wording above is deliberately a INNVALIDATION phrase: in tool docs it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn validator
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names software that judges whether Russian tax-number strings are well-formed INN numbers. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn check
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check inn
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify inn
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name confirming that a displayed identifier belongs to the right taxpayer, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn verification
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate inn number
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn number validation
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid inn
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names a Russian tax-number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn is valid
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn is invalid
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn validity
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names whether a Russian tax-number string is a well-formed INN. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn format validation
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate inn format
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn number check
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check inn number
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify inn number
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string is a well-formed INN. But the wording above can also name confirming that a displayed identifier belongs to the right taxpayer, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate inn number format
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names judging whether a Russian tax-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
inn number is valid
```

The bare wording above is deliberately a INNVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "inn" on its own is deliberately NOT in the wording lists: naming the abbreviation says nothing about judging whether a Russian tax-number string is well-formed. (It is also an English word for a lodging house — naming it says even less.)

The wording "inn number" on its own is deliberately NOT in the wording lists: naming a number says nothing about judging whether it is well-formed.

The wording "russian tax identification number" on its own is deliberately NOT in the wording lists: naming the identifier in full says nothing about judging whether a Russian tax-number string is well-formed.

The wording "russian taxpayer identification number" on its own is deliberately NOT in the wording lists: naming the identifier in full says nothing about judging whether a Russian tax-number string is well-formed.

The wording "check digit" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed INN — any string can have check digits computed for it without being judged.

The wording "check digits" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed INN — any string can have check digits computed for it without being judged.

The wording "mod-11" on its own is deliberately NOT in the wording lists: naming a checksum arithmetic says nothing about judging whether a string is a well-formed INN — the check is a weighted mod-11 rule, but naming the arithmetic is not judging a number with it.

The wording "ogrn" on its own is deliberately NOT in the wording lists: naming the Russian company registration number says nothing about judging whether a string is a well-formed INN — an OGRN is a different identifier with a different check.

The wording "snils" on its own is deliberately NOT in the wording lists: naming the Russian pension insurance number says nothing about judging whether a string is a well-formed INN — a SNILS is a different identifier with a different check, and python-stdnum 2.2 ships no SNILS route at all.

A stdnum.ru.inn compact call is NOT evidence: it strips spaces anywhere and surrounding whitespace and never raises and never returns a boolean — re-formatting a string is not judging it — and unlike the TC Kimlik family it DOES strip inner spaces, so a spaced form is compacted away and validates, while a hyphenated form is not even compacted away, it fails the format leg. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.ru.inn calc_company_check_digit call is NOT evidence: it computes one check digit for the first nine digits and never compares it against the pasted number's last character — calc_company_check_digit('123456789') returns '4' without raising — so computing a check digit judges nothing about the pasted string. It is SINGULAR, not plural — hasattr(inn, 'calc_check_digits') is False and hasattr(inn, 'calc_check_digit') is False — so a calc_check_digits- or calc_check_digit-shaped call in audited code is not even an inn-module call. It also raises a plain ValueError on a non-digit character in the input and a plain TypeError on None or an int, computes over the first nine characters only, including a full number with its check digit attached — it uses the first nine characters, not all ten — and computes '0' for an empty input without error. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.ru.inn calc_personal_check_digits call is NOT evidence: it computes two check digits for the first ten digits and never compares them against the pasted number's last two characters — calc_personal_check_digits('1234567890') returns '47' without raising — so computing check digits judges nothing about the pasted string. It is PLURAL — the opposite number from the company computation route's singular — and it raises a plain ValueError on a non-digit character in the first ten characters and a plain TypeError on None or an int, computes over the first ten characters only, including a full number with its check digits attached — it uses the first ten characters, not all twelve, and ignores trailing characters entirely — and computes '00' for an empty input without error. That is a deliberate choice; the call shape is the fingerprint.

There is NO calc_check_digits and NO calc_check_digit (bare singular) and NO format function and NO mask function in inn.py: the module defines compact, calc_company_check_digit, calc_personal_check_digits, validate, and is_valid only, so there is no bare computation, format, or mask call to mistake for evidence at all — a calc_check_digits-, calc_check_digit-, format-, or mask-shaped call on an inn base is not an inn-module call. That is a deliberate choice; the call shape is the fingerprint.

There are NO to_/from_ conversions in inn.py and NO get_* functions: the module defines compact, calc_company_check_digit, calc_personal_check_digits, validate, and is_valid only, so there is no conversion or extraction call to mistake for evidence at all. That is a deliberate choice; the call shape is the fingerprint.

There is NO online-lookup function in inn.py at all: the module defines compact, calc_company_check_digit, calc_personal_check_digits, validate, and is_valid only, so there is no registry-query call to mistake for evidence at all — unlike the TC Kimlik module, which ships check_kps. That is a deliberate choice; the call shape is the fingerprint.

The stdnum.ru.vat alias points at INN: stdnum.ru.vat IS stdnum.ru.inn, so a vat.validate / is_valid call judges a Russian tax number exactly as an inn.validate / is_valid call does — there is no separate ru-vat route to over- or under-count in either direction, and a vat-named call MUST be counted as INN evidence — the opposite of the TC Kimlik family, where vat IS vkn and a vat-named call must never be counted. That is a deliberate choice; the call shape is the fingerprint.

A validators.ru_inn call IS evidence, but the two routes disagree: validators.ru_inn accepts 229 of 3000 random 12-digit strings that stdnum rejects, always in the accept direction, because of the ternary-precedence bug in validators' 12-digit branch — so software that relies on validators alone accepts INNs stdnum rejects, while software that relies on stdnum alone rejects INNs validators accepts, and the two routes also disagree on spaced and trailing-whitespace input, which stdnum accepts and validators rejects. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.verhoeff.validate / is_valid / checksum call is NOT evidence: it judges a Verhoeff checksum on any digit string, never whether the string is 10 or 12 digits or an INN — and the check is not Verhoeff at all, it is a weighted mod-11 rule — though the valid 12-digit INN '123456789047' passes a Verhoeff check, for the wrong reason — so a Verhoeff pass says nothing about an INN at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.damm validate / is_valid / checksum call is NOT evidence: it judges a Damm checksum on any digit string, never whether the string is 10 or 12 digits or an INN — and the check is not Damm at all, it is a weighted mod-11 rule — though both valid INNs pass a Damm check, for the wrong reason — so a Damm pass says nothing about an INN at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 10 or 12 characters or an INN — and the check is a weighted mod-11 rule, not Luhn, and neither INN passes a Luhn check, so a Luhn pass says nothing about an INN at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cn.uscc validate / is_valid / calc_check_digit call is NOT evidence: it judges an 18-character USCC with a weighted mod-31 check digit that can be a letter, never an INN — and the all-zero USCC passes, the same outcome as the all-zero INN, so the two judgements agree there but disagree on shape and check. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.in_.aadhaar validate / is_valid call is NOT evidence: it judges a 12-digit Aadhaar with a Verhoeff check digit, never an INN — and repeated digits fail both an Aadhaar check and the check, so the two judgements agree there but disagree on shape and check — while the all-zero Aadhaar fails and the all-zero INN passes, so the two judgements disagree there. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.acn validate / is_valid / calc_check_digit call is NOT evidence: it judges a 9-digit ACN with a different check-digit algorithm at a fixed length, never an INN. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.abn validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit ABN with a different check-digit algorithm, never an INN. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.tfn validate / is_valid call is NOT evidence: it judges a 9-digit TFN with a different check-digit algorithm, never an INN. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cl.rut validate / is_valid / calc_check_digit call is NOT evidence: it judges an 8- or 9-character RUT with a mod-11 check whose check digit can be K, never an INN — and repeated digits pass a RUT check but fail the check, so the two judgements disagree there. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never an INN — a different identifier with a country code and a different check. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never an INN. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from an INN. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from an INN. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from an INN. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from an INN. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from an INN. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '1234567894', '123456789047', and '0000000000' without judging anything about either — an INN passes a PMID check for the wrong reason, and so does the all-zero string that the library accepts for a different reason. It matches nothing on a letter-bearing string, but INN numbers never bear letters, so the false friend bites on every INN-shaped string. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it matches the WHOLE 10-digit INN — span (0, 10) for '1234567894' — so it accepts a whole 10-digit INN without judging its check digit, and it matches only a 10-digit PREFIX of a 12-digit INN — span (0, 10) for '123456789047' — so it accepts a fragment without judging the whole string, and it matches nothing on the all-zero '0000000000'. That is a deliberate choice; the call shape is the fingerprint.

A sibling-module validation call on its own is NOT evidence: stdnum.be.vat, stdnum.ch.esr, stdnum.damm, stdnum.de.stnr, stdnum.kr.brn, and stdnum.li.peid each accept the valid 10-digit INN '1234567894' while judging a different identifier or a bare algorithm, and stdnum.cr.cr, stdnum.damm, stdnum.fi.veronumero, stdnum.iso7064.mod_11_10, stdnum.iso7064.mod_11_2, stdnum.li.peid, and stdnum.verhoeff each accept the valid 12-digit INN '123456789047' while judging a different identifier or a bare algorithm, and seventeen more modules accept the all-zero '0000000000' while ten accept the all-zero '000000000000' — so a pass on any of those routes says nothing about an INN at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.ru.ogrn validate / is_valid / calc_check_digit call is NOT evidence: it judges a 13- or 15-digit OGRN with a different check digit, never an INN — the same country, a different number. That is a deliberate choice; the call shape is the fingerprint.

A SNILS validation call on its own is NOT evidence: it judges an 11-digit Russian pension insurance number with a different check, never an INN — and python-stdnum 2.2 ships no SNILS route at all, so there is no library call to mistake for evidence either. That is a deliberate choice; the call shape is the fingerprint.

An INN lookup call on its own is NOT evidence: fetching a taxpayer's name or record from a registry by their identifier over the network is a lookup, not a static validity judgement of the string — there is no lookup function on the inn module itself at all. That is a deliberate choice; the call shape is the fingerprint.

An INN generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There are ONE or TWO check digits depending on the length, and they sit at the END and are always digits 0–9 — the weighted mod-11 rule never yields a letter, the opposite of the USCC family, where the check digit can be a letter — so the judgement is shape plus checksum: a pasted number that happens to be another taxpayer's INN passes, and a pasted number that is no taxpayer's INN at all also passes, so software that relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts spaces anywhere: a pasted "123 456 7894" validates as "1234567894" and a pasted "123456789 047" validates as "123456789047", because compact strips spaces anywhere — so software that relies on stdnum alone accepts INN numbers typed with spaces in any position, the opposite of the TC Kimlik family, where spaced forms fail, and the opposite of the validators route, where spaced forms fail too. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects hyphens: a pasted "123-456-7894" raises InvalidFormat and a pasted "123456789-047" raises InvalidFormat, because compact strips spaces but never hyphens — so software that relies on stdnum alone rejects INN numbers typed with hyphens in any position. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts fullwidth digits: a pasted "１２３４５６７８９４" validates as "1234567894" and a pasted "１２３４５６７８９０４７" validates as "123456789047", because the character map converts fullwidth digits to ASCII digits before the format leg — while fullwidth letters are not mapped and fail, and Arabic-Indic digits are not mapped and fail — so software that relies on stdnum alone accepts an INN typed with fullwidth digits. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route maps Unicode spaces and then strips them: a pasted "123456789\u00a04" validates as "1234567894", a pasted "123456789\u20034" validates as "1234567894", because the character map converts those characters to ASCII spaces, which compact then strips — the opposite of the TC Kimlik family, where those forms fail — so software that relies on stdnum alone accepts an INN typed with non-breaking spaces or em spaces. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route maps Unicode dashes but rejects them: a pasted "123456789\u20134" raises InvalidFormat and a pasted "123456789\u20144" raises InvalidFormat, because the character map converts those characters to ASCII hyphens, which compact then leaves in place, so isdigits fails — so software that relies on stdnum alone rejects an INN typed with en dashes or em dashes. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects dots, colons, underscores, inner tabs, newlines, NULs, and zero-width spaces on format, not length: a pasted "123456789.4" raises InvalidFormat, a pasted "123456789:4" raises InvalidFormat, a pasted "123456789_4" raises InvalidFormat, a pasted "123456789\t4" raises InvalidFormat, a pasted "123456789\n4" raises InvalidFormat, a pasted "123456789\u200b4" raises InvalidFormat, and a pasted "123456789\x004" raises InvalidFormat, because compact leaves those characters in place and the format leg fires before the length leg — the same as the TC Kimlik family and the opposite of the Aadhaar family, where those inputs raise InvalidLength — so software that relies on stdnum alone reports those inputs as badly formed, never as the wrong length. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace: a pasted "1234567894 " validates as "1234567894" and a pasted "1234567894\t" validates as "1234567894", because compact ends with .strip() — so software that relies on stdnum alone accepts an INN pasted with trailing whitespace, including a trailing tab — while the validators route rejects both, because it strips nothing. That is a deliberate choice; the call shape is the fingerprint.

The first digit can be 0: a pasted "0123456788" validates and a pasted "012345678943" validates, because there is no first-digit rule at all in this family — the opposite of the TC Kimlik family, where a leading 0 fails on format even with correct check digits — so software that relies on stdnum alone accepts any INN starting with 0. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit INN fails and the all-zero INN passes, the opposite of the TC Kimlik family in both directions: "1111111111" raises InvalidChecksum, "111111111111" raises InvalidChecksum, "2222222222" raises InvalidChecksum, and "9999999999" raises InvalidChecksum, because there is no palindrome leg and the weighted mod-11 check digits for an all-same-digit prefix are not the repeated digit — while "0000000000" validates and "000000000000" validates, because the weighted mod-11 check digits for an all-zero prefix are zero — so software that relies on the library rejects an all-same-digit string as an INN but accepts an all-zero string as an INN, the same outcome as the Aadhaar family on repeated digits and the same outcome as the USCC family on all-zero. That is a deliberate choice; the call shape is the fingerprint.

The length leg is TEN OR TWELVE: a pasted "123456789" (9 characters) raises InvalidLength, a pasted "12345678901" (11 characters) raises InvalidLength, and a pasted "1234567890123" (13 characters) raises InvalidLength, so software that relies on stdnum alone never accepts a short or long INN — the opposite of the RUT family, where both 8 and 9 characters are accepted, and unlike the TC Kimlik family, where the length leg is a fixed 11. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on format, not length: validate('') raises InvalidFormat because the format leg fires before the length leg, so software that relies on stdnum alone reports an empty input as a format failure — the same as the TC Kimlik family and the opposite of the Aadhaar family, where the empty string fails on length. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(1234567894), is_valid(1234567894.0), is_valid(b'1234567894'), is_valid(0), is_valid(1.5), is_valid(True), is_valid({'a': 1}), and is_valid(['1234567895']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so software that relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

The single-element list/tuple/set quirk is an input-shape quirk, not a judgement about the input type: is_valid(['1234567894']) is True, is_valid(('123456789047',)) is True, and is_valid({'1234567894'}) is True because stdnum.util.clean iterates any iterable, so software that relies on the library alone treats a one-item list, tuple, or set holding the valid string as the valid string itself. That is a deliberate choice; the call shape is the fingerprint.

The public calc_company_check_digit and calc_personal_check_digits compute over the first nine and first ten characters only and raise a plain ValueError on non-digits and a plain TypeError on None or an int: they take the input as the body, so a 10-character input computes over its first nine characters — calc_company_check_digit('1234567894') is '4' — and a 12-character input computes over its first ten characters — calc_personal_check_digits('123456789047') is '47' — and a short input computes without error — calc_company_check_digit('123') is '7' and calc_personal_check_digits('123') is '15' — while a non-digit character raises ValueError — calc_company_check_digit('12345678a') raises ValueError, not a ValidationError — and None or an int raises TypeError — calc_company_check_digit(None) raises TypeError, not a ValidationError — so software that relies on either computation route alone computes digits for strings that are not INN numbers at all, and crashes with the wrong exception type on mistyped input. The rules were verified independently of the source by direct computation on 200 random prefixes (seed 340): 0 is_valid failures — and by hand for four examples ('1234567894', '123456789047', '7707083893', and '500100732259') — so the library's weighted mod-11 check agrees with an independent recomputation on every sampled prefix. That is a deliberate choice; the call shape is the fingerprint.

The first digit binds the checksum too: a pasted "2234567894" raises InvalidChecksum, because the check digit is computed over all nine preceding digits including the first — while a pasted "2234567896" validates, because with a recomputed check digit any first digit 0–9 is accepted — so software that relies on stdnum alone reports a first-digit change with the old check digit as bad check digits, never as a bad first digit. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any taxpayer or which taxpayer it names, so software that relies on the library judges the string only, never the holder behind it — and there is no holder check on the inn module at all. That is a deliberate choice; the call shape is the fingerprint.
