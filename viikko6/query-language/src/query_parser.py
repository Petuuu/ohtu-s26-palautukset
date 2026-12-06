import re
from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(
    r"\s*(?:(?P<operator>>=|=|<)|(?P<identifier>[A-Za-z_][A-Za-z0-9_]*)|(?P<number>\d+))"
)


def _raise_invalid_syntax():
    raise ValueError("Invalid query syntax")


class _Parser:
    def __init__(self, query):
        self._tokens = self._tokenize(query)
        self._position = 0

    def _tokenize(self, query):
        tokens = []
        position = 0

        while position < len(query):
            if not query[position:].strip():
                break

            match = _TOKEN_PATTERN.match(query, position)
            if match is None:
                _raise_invalid_syntax()

            token_type = match.lastgroup
            tokens.append((token_type, match.group(token_type)))
            position = match.end()

        return tokens

    def _consume(self, token_type):
        if self._position >= len(self._tokens):
            _raise_invalid_syntax()

        actual_type, value = self._tokens[self._position]
        if actual_type != token_type:
            _raise_invalid_syntax()

        self._position += 1
        return value

    def _is_keyword(self, keyword):
        return (
            self._position < len(self._tokens)
            and self._tokens[self._position] == ("identifier", keyword)
        )

    def parse(self):
        builders = [self._parse_conjunction()]
        while self._is_keyword("or"):
            self._consume("identifier")
            builders.append(self._parse_conjunction())

        if self._position != len(self._tokens):
            _raise_invalid_syntax()

        if len(builders) == 1:
            return builders[0].build()

        return QueryBuilder().one_of(*builders).build()

    def _parse_conjunction(self):
        builder = self._parse_unary()
        while self._is_keyword("and"):
            self._consume("identifier")
            builder = builder.and_(self._parse_unary())

        return builder

    def _parse_unary(self):
        if self._is_keyword("not"):
            self._consume("identifier")
            return self._parse_unary().negate()

        return self._parse_condition()

    def _parse_condition(self):
        builder = QueryBuilder()
        attribute = self._consume("identifier")
        operator = self._consume("operator")

        if attribute == "team":
            if operator != "=":
                _raise_invalid_syntax()
            return builder.plays_in(self._consume("identifier"))

        value = int(self._consume("number"))
        if operator == ">=":
            return builder.has_at_least(value, attribute)
        if operator == "<":
            return builder.has_fewer_than(value, attribute)

        _raise_invalid_syntax()


def parse(query):
    return _Parser(query).parse()
