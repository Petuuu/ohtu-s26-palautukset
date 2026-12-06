from matchers import All, And, Not, Or, PlaysIn, HasAtLeast, HasFewerThan


class QueryBuilder:
    def __init__(self, matchers=[]):
        self._matchers = matchers

    def _with_matcher(self, matcher):
        return QueryBuilder([*self._matchers, matcher])

    def one_of(self, *builders):
        return self._with_matcher(Or(*(builder.build() for builder in builders)))

    def and_(self, builder):
        return self._with_matcher(builder.build())

    def negate(self):
        return QueryBuilder([Not(self.build())])

    def plays_in(self, team):
        return self._with_matcher(PlaysIn(team))

    def has_at_least(self, value, attr):
        return self._with_matcher(HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self._with_matcher(HasFewerThan(value, attr))

    def build(self):
        if self._matchers:
            return And(*self._matchers)
        return All()
