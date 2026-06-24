class TenantBillingEngine:
    # ──► MEMORY SCALING: Prevents __dict__ overhead for millions of tenants
    __slots__ = ['_tenant_id', '_company_name', '_plan_type', '_usage_credit', '_is_locked']
    
    # ──► CONSTRUCTOR: Initializes instance with type gating
    def __init__(self, tenant_id: str, company_name: str, plan_type: str, usage_credit: int):
        # Temporarily unlock for initialization via Base Object Class
        object.__setattr__(self, '_is_locked', False)
        
        # Strict Input Validations
        if not isinstance(tenant_id, str):
            raise ValueError("Plz Enter Valid tenant_id in text")
        if not isinstance(company_name, str):
            raise ValueError("Plz Enter correct company_name in text")
        if not isinstance(plan_type, str):
            raise ValueError("Plz select Correct plan_type")
        if not isinstance(usage_credit, int) or usage_credit < 0:
            raise ValueError("Credit must be positive number")
            
        # Safe state hydration via Base Class bypass
        object.__setattr__(self, '_tenant_id', tenant_id)
        object.__setattr__(self, '_company_name', company_name)
        object.__setattr__(self, '_plan_type', plan_type)
        object.__setattr__(self, '_usage_credit', usage_credit)
        
        # Activate Hard Lock (Immutability Shield)
        object.__setattr__(self, '_is_locked', True)
        
    @property
    def usage_credit(self):
        return self._usage_credit

    # ──► GLOBAL GATEKEEPER: Intercepts and validates all attribute modifications
    def __setattr__(self, name, value):
        if hasattr(self, '_is_locked') and self._is_locked:
            if name in ['_tenant_id', 'tenant_id', '_company_name', 'company_name']:
                raise AttributeError("Warning! You cannot change this Attribute")
            if name in ['_usage_credit', 'usage_credit']:
                if not isinstance(value, int) or value < 0:
                    raise ValueError("Credit must be positive number")
                    
        object.__setattr__(self, name, value)
        
    # ──► GRACEFUL FALLBACK: Handles missing attributes without crashing the server
    def __getattr__(self, name):
        print(f"⚠️ Warning! Meta-field '{name}' not found in payload.")
        return "CONFIG_NOT_SET"
        
    # ──► ANTI-TAMPER GUARD: Prevents malicious deletion of core fields
    def __delattr__(self, name):
        if hasattr(self, "_is_locked") and self._is_locked:
            raise AttributeError("You Cannot delete anything Everything is locked")
        object.__delattr__(self, name)
