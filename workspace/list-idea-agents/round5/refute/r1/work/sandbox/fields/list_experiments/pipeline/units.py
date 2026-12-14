"""Which population each engine parameter is a share of, so two numbers are compared on one scale.

Own-miss kind K4 (units and sidedness, 7 cases): a liar cap of 0.10 is a share of holders, a design-effect
budget of 0.05 is a share of respondents, and the round-2 claims compared them as if both were shares of
respondents. Every headline number now names its population (headline_schema.json, field "denominator"), and
this module converts or refuses.

    import units as U
    U.population("LiarCap")                      # 'holders'
    U.to_respondents(0.10, "holders", pi=0.3)    # 0.03
    a = ("LiarCap", 0.1)
    b = ("DesignEffectTV", 0.05)
    U.same_scale(a, b)                           # raises UnitError: holders vs respondents
"""

POPULATIONS = {"respondents", "holders", "non_holders", "holders_in_stratum", "non_holders_in_stratum", "items"}

# engine class -> (parameter, population it is a share of, scope note)
PARAMS = {
    "DesignEffectTV": ("eps", "respondents", "P(y1 != y0): share of all respondents whose control answer moves"),
    "DesignEffectMean": ("eta", "items", "|E[y1 - y0]|: control items per respondent, not a share"),
    "LiarCap": ("delta", "holders", "P(w=1 | z=1); with scope='stratum' a share of holders in each y1 stratum"),
    "FalseConfessionCap": ("gamma", "non_holders", "P(w=1 | z=0); with scope='stratum' per y1 stratum"),
    "PrevalenceAtMost": ("c", "respondents", "P(z=1)"),
    "PrevalenceAtLeast": ("c", "respondents", "P(z=1)"),
}


class UnitError(ValueError):
    pass


def population(name, scope="global"):
    if name not in PARAMS:
        raise UnitError(f"{name} has no numeric parameter")
    pop = PARAMS[name][1]
    if scope == "stratum" and pop in ("holders", "non_holders"):
        pop += "_in_stratum"
    return pop


def to_respondents(value, pop, pi=None):
    """Convert a share of a sub-population to a share of all respondents. Needs the prevalence pi for holders
    and non-holders; refuses per-stratum shares (they need the stratum masses, which differ by list)."""
    if pop == "respondents":
        return value
    if pop == "holders":
        if pi is None:
            raise UnitError("a share of holders needs the prevalence pi to become a share of respondents")
        return value * pi
    if pop == "non_holders":
        if pi is None:
            raise UnitError("a share of non-holders needs the prevalence pi")
        return value * (1 - pi)
    raise UnitError(f"cannot convert a share of {pop} to a share of respondents without more data")


def same_scale(a, b, pi=None):
    """a, b = (engine class name, value[, scope]). Returns the two values on a common population, converting to
    respondents when pi is given; raises UnitError when they cannot be compared."""
    pa = population(a[0], a[2] if len(a) > 2 else "global")
    pb = population(b[0], b[2] if len(b) > 2 else "global")
    if "items" in (pa, pb) and pa != pb:
        raise UnitError(f"{a[0]} is in items, {b[0]} is a share; no common scale")
    if pa == pb:
        return a[1], b[1], pa
    if pi is None:
        raise UnitError(f"{a[0]} is a share of {pa}, {b[0]} of {pb}; give the prevalence to compare them")
    return to_respondents(a[1], pa, pi), to_respondents(b[1], pb, pi), "respondents"
