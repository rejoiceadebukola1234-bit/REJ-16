
"""Parser for the REJ-16 assembly language."""

from dataclasses import dataclass, field

from .lexer import Lexer, Token


class ParserError(Exception):
    """Raised when assembly syntax is invalid."""


@dataclass
class Operand:
    """Represents an assembly operand."""

    kind: str
    value: object
    extra: object = None


@dataclass
class Instruction:
    """Represents one assembly instruction."""

    mnemonic: str
    operands: list = field(default_factory=list)
    line: int = 0


@dataclass
class Label:
    """Represents a label declaration."""

    name: str
    line: int


@dataclass
class AssemblyProgram:
    """Complete parsed assembly program."""

    statements: list = field(default_factory=list)


class Parser:
    """Converts lexer tokens into structured statements."""

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def _current(self):
        return self.tokens[self.position]

    def _peek(self, offset=1):
        index = self.position + offset

        if index >= len(self.tokens):
            return self.tokens[-1]

        return self.tokens[index]

    def _advance(self):
        token = self._current()

        if token.type != "EOF":
            self.position += 1

        return token

    def _match(self, *token_types):
        if self._current().type in token_types:
            return self._advance()

        return None

    def _expect(self, token_type, description):
        token = self._current()

        if token.type != token_type:
            raise ParserError(
                f"Expected {description} at line {token.line}, "
                f"column {token.column}; found {token.value!r}."
            )

        return self._advance()

    def _skip_newlines(self):
        while self._match("NEWLINE"):
            pass

    def _parse_number(self):
        sign = 1

        if self._match("MINUS"):
            sign = -1
        else:
            self._match("PLUS")

        token = self._expect("NUMBER", "a number")
        value = token.value.replace("_", "")

        try:
            if value.lower().startswith("0x"):
                number = int(value, 16)
            elif value.lower().startswith("0b"):
                number = int(value, 2)
            else:
                number = int(value, 10)
        except ValueError as exc:
            raise ParserError(
                f"Invalid number {token.value!r} at line {token.line}."
            ) from exc

        return Operand("immediate", sign * number)

    def _parse_operand(self):
        token = self._current()

        if token.type == "LBRACKET":
            self._advance()

            base = self._expect(
                "IDENT",
                "a base register",
            )

            self._expect("RBRACKET", "']'")

            return Operand(
                "register_indirect",
                base.value.upper(),
            )

        if token.type in ("MINUS", "PLUS", "NUMBER"):
            return self._parse_number()

        if token.type == "IDENT":
            identifier = self._advance().value

            if identifier.upper().startswith("R"):
                suffix = identifier[1:]

                if suffix.isdigit():
                    register_number = int(suffix)

                    if 0 <= register_number <= 7:
                        return Operand(
                            "register",
                            f"R{register_number}",
                        )

            return Operand(
                "identifier",
                identifier,
            )

        raise ParserError(
            f"Invalid operand at line {token.line}, "
            f"column {token.column}."
        )

    def _parse_instruction(self):
        mnemonic_token = self._expect(
            "IDENT",
            "an instruction mnemonic",
        )

        mnemonic = mnemonic_token.value.upper()
        operands = []

        if self._current().type not in ("NEWLINE", "EOF"):
            operands.append(self._parse_operand())

            while self._match("COMMA"):
                operands.append(self._parse_operand())

        if self._current().type not in ("NEWLINE", "EOF"):
            token = self._current()

            raise ParserError(
                f"Unexpected token {token.value!r} at "
                f"line {token.line}, column {token.column}."
            )

        return Instruction(
            mnemonic=mnemonic,
            operands=operands,
            line=mnemonic_token.line,
        )

    def parse(self):
        """Parse all statements in the token stream."""
        program = AssemblyProgram()

        while self._current().type != "EOF":
            self._skip_newlines()

            if self._current().type == "EOF":
                break

            if (
                self._current().type == "IDENT"
                and self._peek().type == "COLON"
            ):
                label_token = self._advance()
                self._advance()

                program.statements.append(
                    Label(
                        name=label_token.value,
                        line=label_token.line,
                    )
                )

                if self._current().type not in ("NEWLINE", "EOF"):
                    raise ParserError(
                        f"Place instructions on the next line "
                        f"after label {label_token.value!r}."
                    )

                continue

            if self._current().type != "IDENT":
                token = self._current()

                raise ParserError(
                    f"Expected an instruction at line {token.line}, "
                    f"column {token.column}."
                )

            program.statements.append(
                self._parse_instruction()
            )

            self._skip_newlines()

        return program


def parse(source):
    """Convenience function for parsing assembly source."""
    tokens = Lexer(source).tokenize()
    return Parser(tokens).parse()
