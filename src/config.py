# ===== Single place to edit site-wide settings =====
DOMAIN = "praccountingtristate.com"
EMAIL = "keith@praccountingtristate.com"   # Cloudflare Email Routing -> keith3830@mail.grokbot.com
PHONE = "(859) 534-9693"
PHONE_TEL = "+18595349693"
# Contact form: FormSubmit.co (free, works on any static host). First submission triggers a one-time activation email.
FORM_ACTION = "https://formsubmit.co/keith3830@mail.grokbot.com"
FIRM = "PR Accounting and Tax"
LEGAL = "a DBA of L and L Sales and Service LLC"
LOCATION = "Burlington, Kentucky"
FEES_EFFECTIVE = "December 11, 2026"

# [DRAFT] Google Business Profile direct "Ask for reviews" link.
# Replace the placeholder below with the real link from the Google Business Profile
# (format: https://g.page/r/<GOOGLE_REVIEW_ID>/review). While the value still contains "[",
# the review buttons point to the site's own /review.html page instead, so no link is broken,
# and a small DRAFT note appears under the buttons.
GOOGLE_REVIEW_URL = "https://g.page/r/CUfp-2yMLsylEBM/review"  # Real Google review link (set Dec 14, 2026)

# ===== Prepaid tax-return certificate (gift-certificate.html) =====
CERT_PRICE = "359.00"      # $299 base + $60 e-file fee; fee/total amounts are computed in build.py
# Processing fee shown as a separate line item on the certificate page. Keith chose ONE QuickBooks payment link
# with the fee charged on EVERY payment method (credit card, debit card, bank transfer/ACH). Because it applies
# uniformly to all payment methods, it is a price component of the certificate, not a card surcharge, so the
# card-network surcharge rules (Visa 3% cap, no debit/prepaid surcharging, advance notice) do not apply to it.
# Keith originally asked for 3.5%; 2.99% is QuickBooks' online card rate. The QuickBooks payment link amount
# must match the total shown here ($359.00 + fee). Set to 0 to remove the fee line.
CARD_FEE_PCT = 2.99
# QuickBooks Payments payment link for the certificate (opens in a new tab). If this is ever set back to a
# placeholder containing "[", the button points to /contact.html and a DRAFT note shows instead.
QB_CERT_PAYMENT_URL = "https://connect.intuit.com/portal/app/CommerceNetwork/view/scs-v1-dbdc315049164f96b73610c9d0e8d442d9956afe0a8945aba10728a2fa9b8c32004d62b1c2e24b32bbe3804fb4d4314a-0?locale=EN_US"
