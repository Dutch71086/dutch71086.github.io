# Earn More

Static educational site at https://dutch71086.github.io/.

## Run locally

No install, build tool, runtime secret or database is needed.

```sh
python3 -m http.server 8000
```

Open http://localhost:8000/. All pages work without JavaScript. The homepage retains the pre-existing asynchronous Google AdSense loader.

## Validate

```sh
python3 -m unittest discover -s tests -v
```

Tests cover internal links and fragments, navigation, metadata, the sitemap, existing ads.txt identity, removal of deceptive forms/checkouts, advertising-loader placement and structural page-size budgets. There is no separate compilation, type-check or lint toolchain.

## Before AdSense review or commercial launch

This code reduces policy and user-experience risks; it does **not** guarantee AdSense approval or earnings.

1. Confirm and publish the real legal operator identity and a monitored private support/privacy contact. The current public GitHub issues route is only for non-sensitive content questions. Do not submit a site with unresolved identity/contact disclosures.
2. Verify the existing `ca-pub-4936383832290016` in the homepage script and metadata, and `pub-4936383832290016` in ads.txt, belong to the intended AdSense account. These values came from the repository; account ownership and approval status are unverified. Never replace them with sample IDs.
3. Review actual Google Auto ads and consent configuration. The existing homepage loader remains to avoid disabling a potentially approved account or its review verification. Manual SPOT slots, the sticky overlay and anti-adblock prompt were removed. No local CMP has been added. If required consent cannot be confirmed, prevent ad serving to affected visitors until fixed.
4. In AdSense Privacy & messaging, configure a Google-certified CMP where required (including applicable EEA, UK and Switzerland traffic), appropriate US state privacy messages and other legally required choices. Confirm the actual experience in the relevant regions. The privacy policy is not a consent mechanism.
5. Review all guide content for accuracy, rights and usefulness. The old unverified personal earnings story is now explicitly hypothetical; former offers are free guides. No product inventory, delivery, refund promises, testimonials, credentials or financial results have been invented.
6. Review privacy and terms against actual business practices and applicable law; obtain qualified advice if needed. Update them before collecting data or selling anything.
7. Approve and merge the PR, verify the GitHub Pages deployment, then click through desktop/mobile navigation, contact, guides, privacy and terms. Confirm `/ads.txt`, `/robots.txt` and `/sitemap.xml` on the deployed domain. Deployment and merge require owner approval.
8. Sign into AdSense, accept its terms, provide accurate identity/payment/tax information, add the site and use the account-provided ownership verification method. Submit/request review and address Google's feedback. Do not invent a Search Console verification token or confuse it with an AdSense account meta tag.

## Policy references

- [Eligibility](https://support.google.com/adsense/answer/9724?hl=en)
- [Site quality](https://support.google.com/adsense/answer/7299563?hl=en)
- [Publisher policies](https://support.google.com/adsense/answer/10502938?hl=en)
- [Ads.txt](https://support.google.com/adsense/answer/12171612?hl=en) — recommended, not a universal approval prerequisite
- [Google CMP](https://support.google.com/adsense/answer/16918505?hl=en)

No minimum word count, article count, traffic threshold, revenue level or approval timeline is promised.
