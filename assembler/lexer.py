
"""Lexer for the REJ-16 assembly language."""

from dataclasses import dataclass


class LexerError(Exception):
    """Raised when invalid characters are found in source code."""


@dataclass(frozen=True)
class Token:
    """Represents one token in REJ-16 assembly source."""

    type: str
    value: str
    line: int
    column: int

    def __repr__(self):
        return (
            f"Token(type={self.type!r}, value={self.value!r}, "
            f"line={self.line}, column={self.column})"
        )


class Lexer:
    """Converts REJ-16 assembly source into a sequence of tokens."""

    SINGLE_CHARACTER_TOKENS = {
        ",": "COMMA",
        ":": "COLON",
        "[": "LBRACKET",
        "]": "RBRACKET",
        "+": "PLUS",
        "-": "MINUS",
        ".": "DOT",
    }

    def __init__(self, source):
        if not isinstance(source, str):
            raise TypeError("Assembly source must be a string.")

        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1
        self.tokens = []

    def _current(self):
        """Return the current character or an empty string."""
        if self.position >= len(self.source):
            return ""

        return self.source[self.position]

    def _peek(self, offset=1):
        """Look ahead without advancing."""
        position = self.position + offset

        if position >= len(self.source):
            return ""

        return self.source[position]

    def _advance(self):
        """Consume one character and update its location."""
        char = self._current()

        if char == "":
            return ""

        self.position += 1

        if char == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1

        return char

    def _add_token(self, token_type, value, line, column):
        """Add a token to the output."""
        self.tokens.append(
            Token(token_type, value, line, column)
        )

    def _read_identifier(self):
        """Read identifiers, mnemonics, labels, and register names."""
        start_line = self.line
        start_column = self.column
        start = self.position

        self._advance()

        while True:
            char = self._current()

            if not (char.isalnum() or char == "_"):
                break

            self._advance()

        value = self.source[start:self.position]

        self._add_token(
            "IDENT",
            value,
            start_line,
            start_column,
        )

    def _read_number(self):
        """Read decimal, hexadecimal, and binary integer literals."""
        start_line = self.line
        start_column = self.column
        start = self.position

        if self._current() == "0" and self._peek().lower() in ("x", "b"):
            prefix = self._peek().lower()

            self._advance()
            self._advance()

            valid_digits = (
                "0123456789abcdefABCDEF"
                if prefix == "x"
                else "01"
            )

            digit_count = 0

            while True:
                char = self._current()

                if char in valid_digits:
                    digit_count += 1
                    self._advance()
                elif char == "_":
                    self._advance()
                else:
                    break

            if digit_count == 0:
                raise LexerError(
                    f"Invalid number at line {start_line}, "
                    f"column {start_column}."
                )

        else:
            while self._current().isdigit() or self._current() == "_":
                self._advance()

        value = self.source[start:self.position]

        self._add_token(
            "NUMBER",
            value,
            start_line,
            start_column,
        )

    def _skip_comment(self):
        """Skip semicolon and double-slash comments."""
        while self._current() not in ("", "\n"):
            self._advance()

    def tokenize(self):
        """Tokenize the complete assembly source."""
        while self.position < len(self.source):
            char = self._current()

            if char in (" ", "\t"):
                self._advance()
                continue

            if char in ("\n", "\r"):
                token_line = self.line
                token_column = self.column

                if char == "\r" and self._peek() == "\n":
                    self._advance()
                    self._advance()
                else:
                    self._advance()

                self._add_token(
                    "NEWLINE",
                    "\n",
                    token_line,
                    token_column,
                )
                continue

            if char == ";":
                self._skip_comment()
                continue

            if char == "/" and self._peek() == "/":
                self._advance()
                self._advance()
                self._skip_comment()
                continue

            if char.isalpha() or char == "_":
                self._read_identifier()
                continue

            if char.isdigit():
                self._read_number()
                continue

            if char in self.SINGLE_CHARACTER_TOKENS:
                token_line = self.line
                token_column = self.column
                token_type = self.SINGLE_CHARACTER_TOKENS[char]

                self._advance()

                self._add_token(
                    token_type,
                    char,
                    token_line,
                    token_column,
                )
                continue

            raise LexerError(
                f"Unexpected character {char!r} at "
                f"line {self.line}, column {self.column}."
            )

        self._add_token(
            "EOF",
            "",
            self.line,
            self.column,
        )

        return self.tokens


def lex(source):
    """Convenience function for tokenizing assembly source."""
    return Lexer(source).tokenize()
