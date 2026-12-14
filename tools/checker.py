# The Python Primer exercise checker. Run this cell once (Shift+Enter).
# check("03", main)   runs your main() on every test of exercise 03
# run(main, "4 5")    runs main() once, as if you had typed "4 5" as the input
import builtins as _builtins
import io as _io
import sys as _sys
import traceback as _traceback
from contextlib import redirect_stdout as _redirect_stdout


def _run_once(program, given):
    """Run program() with `given` as its input. Return (output, error message or None)."""
    stdin = _io.StringIO(given)

    def fake_input(prompt=""):
        if prompt:
            print(prompt, end="")
        line = stdin.readline()
        if not line:
            raise EOFError("EOF when reading a line (there is no more input)")
        return line[:-1] if line.endswith("\n") else line

    saved_input, saved_stdin = _builtins.input, _sys.stdin
    scope = getattr(program, "__globals__", {})
    saved_global = scope.get("input")
    out = _io.StringIO()
    error = None
    _builtins.input, _sys.stdin = fake_input, stdin
    if saved_global is not None:
        scope["input"] = fake_input
    try:
        with _redirect_stdout(out):
            program()
    except SystemExit:
        pass
    except BaseException as exc:  # show the learner what went wrong, then carry on
        frames = _traceback.extract_tb(exc.__traceback__)[1:]
        where = f" (line {frames[-1].lineno})" if frames else ""
        error = "".join(_traceback.format_exception_only(type(exc), exc)).strip() + where
    finally:
        _builtins.input, _sys.stdin = saved_input, saved_stdin
        if saved_global is not None:
            scope["input"] = saved_global
    return out.getvalue(), error


def _show(text, indent="      "):
    if text == "":
        return indent + "(nothing)"
    shown = text[:-1] if text.endswith("\n") else text + "   ⟵ no newline at the end"
    return "\n".join(indent + line.replace("\t", "→   ") for line in shown.split("\n"))


def run(program, given=""):
    """Run program() once with `given` as its input, and show what it printed."""
    output, error = _run_once(program, given)
    print(output, end="" if output.endswith("\n") or not output else "\n")
    if error:
        print(f"✗ Your program stopped with an error: {error}")


def check(number, program):
    """Run program() on every test of exercise `number` and report the result."""
    number = str(number).zfill(2)
    if number not in TESTS:
        print(f"There is no exercise {number} in this notebook.")
        return
    name, tests = TESTS[number]
    passed, failure = 0, None
    for i, (given, expected) in enumerate(tests, 1):
        output, error = _run_once(program, given)
        if error is None and output == expected:
            passed += 1
        elif failure is None:
            failure = (i, given, expected, output, error)
    if failure is None:
        print(f"✓ {name}: all {len(tests)} tests passed. Well done!")
        return
    i, given, expected, output, error = failure
    print(f"✗ {name}: {passed} of {len(tests)} tests passed\n")
    print(f"  Test {i:02d} gave this input:\n{_show(given)}\n")
    print(f"  Expected this output:\n{_show(expected)}\n")
    print(f"  Your program printed:\n{_show(output)}")
    if error:
        print(f"\n  Then it stopped with an error: {error}")
    elif output.split() == expected.split():
        print("\n  Hint: the words match, but the spaces, tabs or line breaks are different "
              "(a tab shows as →).")
    elif expected and output.endswith(expected):
        print("\n  Hint: your program printed something extra first. "
              "Is there a prompt inside input(\"...\")? Leave it out: the tests compare everything.")
