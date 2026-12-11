FUNCTION_BLOCK FB_DevCompletionCounter
VAR_INPUT
    Done : BOOL;
    Reset : BOOL;
END_VAR
VAR_OUTPUT
    Count : UDINT := 0;
END_VAR
VAR
    Initialized : BOOL := FALSE;
    LastDone : BOOL := FALSE;
END_VAR
IF Reset THEN
    Count := 0;
ELSIF Initialized AND Done AND NOT LastDone THEN
    Count := Count + 1;
END_IF;
LastDone := Done;
Initialized := TRUE;
END_FUNCTION_BLOCK

