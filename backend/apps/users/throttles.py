from rest_framework.throttling import ScopedRateThrottle


class LoginThrottle(ScopedRateThrottle):
    """Login endpointiga brute-force himoya — settings.DEFAULT_THROTTLE_RATES['login']"""
    scope = "login"


class RegisterThrottle(ScopedRateThrottle):
    """Register spam himoya — settings.DEFAULT_THROTTLE_RATES['register']"""
    scope = "register"

class CheckoutThrottle(ScopedRateThrottle):
    scope = "checkout"

class PromoCheckThrottle(ScopedRateThrottle):
    scope = "promo_check"

class ReviewThrottle(ScopedRateThrottle):
    scope = "review"

class VerifyEmailThrottle(ScopedRateThrottle):
    scope = "verify_email"

class PasswordThrottle(ScopedRateThrottle):
    scope = "password"

class WishlistThrottle(ScopedRateThrottle):
    scope = "wishlist"
