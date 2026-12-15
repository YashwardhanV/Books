# 8. Voice agents

## What you will build

A reader asks aloud, “What is a checkpoint?” Your system should answer briefly, show the source and stop when the reader interrupts. You will build a turn controller and a local audio-file demonstration. Then you will design the live connection to your own Shelf engine. You will measure the delay a listener actually experiences and separate recognition errors from retrieval errors.

## Java bridge

> Think of a Java media application with event listeners for recording, transcription and playback. Each callback may arrive after the user has moved on. A generation counter lets the application ignore obsolete callbacks. You will use a turn identifier for the same purpose. Cancellation asks running work to stop. Checking the identifier protects the output if cancellation arrives too late.

## Concepts

### A spoken question has several representations

A microphone produces a changing electrical signal. An audio device samples it into a sequence of numbers. Speech recognition converts those samples into a text transcript. Your existing agent answers the transcript using evidence. A speech synthesizer converts the answer back into playable sound.

Speech to text, abbreviated STT, performs recognition. Text to speech, abbreviated TTS, performs synthesis. A pipeline with separate recognition, reasoning and synthesis stages lets you inspect the output of each stage. This is particularly useful when you already have a text system with citation checks.

Imagine the listener hears “A checkpoint stores an entire database.” The error could have several sources. The recognizer might have heard “What is a database checkpoint?” The retrieval system might have selected a database chapter. The model might have overstated a correct passage. The synthesizer might have spoken an earlier answer.

A transcript, source identifier, verified answer and playback turn identifier let you narrow the search. Protect those records according to their sensitivity. A spoken question may contain another person's voice or an accidental private aside. Keep only the evidence needed for the chosen diagnostic purpose.

### Count the audio before you send it

A sample rate tells you how many measurements occur each second for each channel. The lab accepts 16,000 samples per second, one channel and 16-bit integer samples. Pulse-code modulation, or PCM, represents the waveform as sample values. At 16 bits, each sample uses two bytes.

One second therefore contains 32,000 bytes of raw sample data. Ten seconds contains 320,000 bytes. A 20-millisecond frame holds 320 samples, or 640 bytes. A frame here means a short processing block. Audio libraries also use “frame” for one sample from each channel, so check the local definition.

A WAV file provides a container with format information and sample data. The file extension alone cannot tell you the rate, channel count or sample width. A phone recording may use compressed audio inside a different container. Renaming the file changes none of those properties.

If a recognizer expects 16 kHz and you provide another rate without conversion, timing or recognition can suffer. Use an appropriate decoder and resampler before the recognition boundary. A resampler changes how often the waveform is measured while preserving the intended duration. Our demonstration rejects unsupported inputs to keep that operation explicit.

Clipping occurs when a signal exceeds the available range and its peaks flatten. A recognizer cannot reliably reconstruct the lost detail. Room echo, fan noise and overlapping speakers introduce other errors. Changing the language model that answers the question will rarely fix a clipped recording. Inspect the earliest representation that might be wrong.

### Who has the floor?

A voice interface needs rules for deciding when the user has finished speaking and when the assistant may start. A **turn** is one contribution to the conversation. A turn controller tracks the current interaction and handles events that arrive while another stage is still running.

The simplest interface uses push-to-talk. The user presses a control, speaks and releases it. Release gives the system an explicit end signal. This is a good first design for a study tool. It avoids guessing whether a pause between two technical terms means the question is complete.

A hands-free interface often uses voice activity detection, or VAD. It estimates which audio intervals contain speech. An endpoint detector combines that information with timing and sometimes linguistic clues to decide when an utterance ends. A quiet interval is evidence about speech activity. It does not establish that the thought is complete.

Consider “Explain the difference between sampling … and elicitation.” A short silence threshold might submit a question about sampling before the second term arrives. A long threshold keeps the listener waiting after every short question. Measure both false endings and added delay. A single latency number hides the cost of frequent interruptions.

A small buffer of audio from just before speech detection can preserve the first consonant. This is sometimes called pre-roll. A rolling buffer of 200 milliseconds at the lab format holds 6,400 bytes. Keep it in memory and discard it when unnecessary. Tell the user when the microphone is active.

A partial transcript is an early guess. As more audio arrives, the recognizer may rewrite previous words. “Book four” can become “book fourteen”. You can display a partial transcript or prepare a reversible lookup. Reserve final commitments and consequential operations for a confirmed interpretation.

### Barge-in and the old answer problem

**Barge-in** means the user begins speaking while the assistant is talking. A useful system quickly stops the old audio and listens. That requires more than cancelling a model request. Audio may already be queued inside the application, the playback library or a device buffer.

Suppose turn 4 asks about checkpoints. The model produces two sentences. The first is playing when the user asks about queues. Assign turn 5 immediately. Stop playback, discard queued frames from turn 4 and request cancellation of old work. Every callback checks the active identifier before publishing another result.

What if a slow text generator ignores the cancellation request? Its response still carries turn 4. The output layer discards it. What if a synthesizer already handed samples to the speaker? The application can flush controllable buffers, but some sound may already be in flight. Measure the delay until audible silence.

A microphone can also hear the assistant's own voice. The detector may interpret that sound as a new user turn. Headphones reduce acoustic feedback in a first demonstration. A hands-free loudspeaker design may need echo cancellation using a reference to the audio being played. Test it in the intended room.

A user may interrupt with a correction rather than another question. “No, I meant chapter seven” depends on the previous topic. Preserve the relevant conversational state. Keep that state separate from permission to perform an action. An interruption should never silently confirm an unfinished request.

### Give latency a start and a finish

A listener usually cares about the delay between finishing a question and hearing the first meaningful response. Engineers may measure the first generated text token because it is convenient. That timestamp excludes recognition, playback buffering or both, depending on the chosen start. Define your measurement before optimizing.

The following figures are an illustrative design budget. They are invented targets for reasoning about the pipeline. They are not measurements of your computer. The stages are sequential in this example.

| Stage | Target | Cumulative |
|:--|--:|--:|
| Detect end | 180 ms | 180 ms |
| Final transcript | 310 ms | 490 ms |
| Retrieve | 45 ms | 535 ms |
| Verified first phrase | 370 ms | 905 ms |
| First speech buffer | 160 ms | 1,065 ms |
| Playback starts | 55 ms | 1,120 ms |

The total is 1.12 seconds. A target of one second leaves a gap of 120 milliseconds. Cutting retrieval from 45 milliseconds to zero cannot close it alone. Reducing the first verified phrase from 370 to 240 milliseconds would save 130 if everything else stayed the same.

Reducing the silence threshold by 130 milliseconds appears to save the same amount. It may also cut off more questions. Track endpoint errors and time to a correct answer alongside the first-audio metric. A quick wrong response can cost the user another full turn.

A streaming recognizer processes audio while the user speaks. If it finishes most of its work before the last word, only the remaining recognition time belongs in the post-speech delay. Adding the entire recognition duration would double-count overlapping work. Use timestamps on a shared timeline.

A streaming synthesizer may start producing audio while later text is still being generated. The first sentence must be supportable before it becomes audible. A later correction cannot silently replace words the user has already heard. For questions about a source, verify the first claim and citation before releasing that phrase.

Report a median for typical behaviour and a high percentile for slower experiences. The 95th percentile is a threshold at or below which roughly 95 percent of observations fall. Compute it over complete turns. Adding six individual stage percentiles generally gives a different quantity. The slowest examples for each stage may be different turns.

### Speak for an ear and cite for an eye

A text answer can include several links, a table and a code block. A spoken answer arrives in sequence. The listener cannot quickly glance back at a nested clause. Start with the direct answer. Give one short source cue. Offer detail through the screen or a follow-up request.

For our example the spoken output is “A checkpoint records completed work. Source, notes, chapter seven.” The screen holds `book://notes/c7` and the quotation. Reading every punctuation character in that URI would delay the useful answer. The short spoken cue and precise display reference serve different needs.

Technical terms deserve a pronunciation check. An engine may read “SQL” as a word or as individual letters. “MCP” may sound clearer with spaces. Keep a presentation layer for pronunciation choices. Preserve the original text and source identifiers for verification and copying.

A useful voice agent also knows when to ask a short question. If the recognizer produces “part four” and two collections match, ask for the title. Avoid reading a long list aloud. Confirm the distinction that changes the answer. Keep a visible transcript so the reader can correct a technical term without repeating everything.

## Build it

### Step 1 · Control which reply can speak

The first listing is a deterministic text simulation. Its fake answerer recognises one topic and supplies a known source. The response model binds the text to a turn and a permitted URI. The output function checks whether the reply still belongs to the active turn.

**Listing 8.1** · `turn.py`

```python
from typing import Literal

from pydantic import BaseModel, Field


class Reply(BaseModel, extra="forbid"):
    turn: int
    text: str = Field(min_length=1, max_length=120)
    source: Literal["book://notes/c7"]


class FakeModel:
    def answer(self, question: str, turn: int) -> Reply:
        words = question.lower().replace("?", "").split()
        if "checkpoint" not in words:
            raise ValueError("Please repeat the topic")
        return Reply(
            turn=turn,
            source="book://notes/c7",
            text="A checkpoint records completed work.",
        )


def speak(reply: Reply, current: int) -> str:
    if reply.turn != current:
        return "discarded"
    return reply.text + " Source, notes, chapter seven."


if __name__ == "__main__":
    first = FakeModel().answer("What is a checkpoint?", 4)
    print(speak(first, 4))
    print(speak(first, 5))
    delays = (180, 310, 45, 370, 160, 55)
    print(sum(delays), "ms")
```

**Expected output**

```
A checkpoint records completed work. Source, notes, chapter seven.
discarded
1120 ms
```

The first call receives reply 4 while turn 4 is active. The second receives the same reply after the conversation moves to turn 5. The word “discarded” is a diagnostic for the test. An audio adapter must suppress that branch entirely. It should never speak the diagnostic to the listener.

In a larger system, the controller assigns the turn number. A generated response should have no authority to choose its own active identifier. Attach the identity in trusted application code. Carry it through recognition, retrieval, generation, synthesis and the audio queue.

One comparison before playback is insufficient for a long utterance. A streaming player should check ownership for each queued chunk and respond to a stop signal. Keep the queue short enough to meet an interruption target. A full second of buffered audio can undermine an otherwise fast cancellation path.

The fake answerer looks for a keyword. It cannot distinguish “What is a checkpoint?” from “Which statements about a checkpoint are false?” Its purpose is to isolate turn handling. Replace that behaviour with your verified retrieval and answer pipeline when integrating Shelf.

### Step 2 · Connect a recorded voice

**Runs on your machine.** The next program uses the local whisper.cpp command-line recognizer and eSpeak NG for speech. It accepts a short WAV recording of your own voice asking the checkpoint question. You need an installed recognition model and working audio output. No hosted speech service is required.

The companion explains the configuration and input format. Keep the recording short and use only audio you intend to process. This example handles one file at a time. It does not open the microphone, stream speech or implement live barge-in.

**Listing 8.2** · `voice.py`

```python
import os
import subprocess
import sys
import wave
from pathlib import Path
from time import perf_counter

from dotenv import load_dotenv
from turn import FakeModel, speak


def transcribe(file: Path) -> str:
    with wave.open(str(file), "rb") as audio:
        if (
            audio.getframerate(),
            audio.getnchannels(),
            audio.getsampwidth(),
        ) != (16000, 1, 2):
            raise ValueError("Use 16 kHz mono PCM16")
        if not 1 <= audio.getnframes() <= 16000 * 15:
            raise ValueError("Use a short recording")
    result = subprocess.run(
        [
            "whisper-cli",
            "-m",
            os.environ["WHISPER_MODEL"],
            "-f",
            str(file.resolve()),
            "-nt",
            "-np",
            "-l",
            "en",
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=45,
    )
    return result.stdout.strip()


def play(text: str) -> None:
    subprocess.run(
        ["espeak-ng", "--stdin"],
        input=text,
        text=True,
        check=True,
        timeout=30,
    )


def main(file: Path) -> None:
    load_dotenv()
    start = perf_counter()
    question = transcribe(file)
    heard = perf_counter()
    answer = FakeModel().answer(question, 1)
    ready = perf_counter()
    print(answer.source)
    play(speak(answer, 1))
    end = perf_counter()
    for key, seconds in [
        ("recognition", heard - start),
        ("answer", ready - heard),
        ("playback including speech", end - ready),
    ]:
        print(key, round(seconds * 1000), "ms")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
```

**Expected display with a recognized checkpoint question**

```
book://notes/c7
recognition <measured> ms
answer <measured> ms
playback including speech <measured> ms
```

The first check reads format information before starting recognition. The sample count limits the accepted duration to fifteen seconds. A public upload service would also need a byte limit, content validation and isolated decoding. This local script expects a trusted recording that you created for the lab.

The recognizer receives a model path through an environment variable. The command asks for English text without timestamps and suppresses extra printing. The script captures the transcript and passes it to the deterministic answerer. A different transcript may cause a clarification error. That is useful evidence when tuning recording quality.

The speech command receives text on standard input. It avoids asking a shell to interpret generated content. The fixed response also limits the amount of speech. A richer application should handle synthesis errors and offer a readable transcript if audio is unavailable.

The timing output uses a monotonic performance counter. Recognition includes starting a command and loading a model. The answer stage is a tiny lookup. The last stage waits for the speech command to finish. It therefore includes the duration of the spoken sentence. It cannot tell you the exact instant the first sample reached the listener.

This distinction explains why the printed timings should not be compared directly with the six-stage target table. A file has no live endpoint decision. The demo has no real retrieval delay. A command that exits after speaking reports a completion time. To measure first audible sound, instrument the playback callback or perform a controlled recording of the exchange.

### Step 3 · Follow one interruption through a live design

At time zero the user releases push-to-talk for turn 12. At 260 milliseconds the recognizer finishes. Retrieval returns at 320 milliseconds. At 600 milliseconds the agent submits the first verified phrase to synthesis. At 680 milliseconds the reader presses the control again.

The controller marks turn 13 active before starting new recognition. It tells the player to stop and sends a cancellation signal to the old synthesizer. At 720 milliseconds a completed buffer from turn 12 arrives. The player compares its owner with 13 and discards it. No old answer starts during the new question.

Now change the timing. The first buffer from turn 12 began playing at 650 milliseconds. The user interrupts at 680. Some speech has already been heard. The old buffer cannot be made unheard. The correct measure is how quickly playback stops after the interruption and whether any old chunks begin afterward.

Store the transcript for turn 13 under its own identity. An old completion must never overwrite the current transcript or source card. The visual display needs the same ownership checks as the speaker. A student who reads the wrong citation can be misled even when the audio is correct.

### Step 4 · Diagnose a missed technical term

Suppose a recording of “What is MCP sampling?” yields “What is empty sampling?” The retrieval system returns a statistics chapter. The answer is coherent and the citation is accurate for that chapter. The first error occurred in recognition. Replacing the retrieval ranker could hide the symptom without repairing the cause.

Compare the recorded question with a manually typed transcript through the same text pipeline. If the typed question retrieves the right chapter, inspect recognition. If both choose the wrong source, inspect search and ranking. If both choose the right source but speak a wrong claim, inspect answer generation and presentation.

Word error rate is a common recognition measure. Add substitutions, deletions and insertions needed to align the transcript with a reference. Divide by the number of words in the reference. One substitution in a five-word question gives 20 percent under that tokenization. A single changed book number can matter more than several missing filler words.

Track recognition of important entities separately. Record whether the intended title, chapter number and technical term survived. Then record whether the final answer used the correct source. This connects an audio metric to the learning task.

### Step 5 · Read a small timing trace

Consider three complete turns with first-audio delays of 910, 1,120 and 2,480 milliseconds. The middle value is 1,120 milliseconds. The slowest turn began immediately after the application opened. Its recognizer loaded model weights from disk. The other turns reused a running recognizer.

A single average of about 1,503 milliseconds conceals that difference. Separate cold starts from warm requests. A student who asks one question each morning may experience mostly cold starts. Someone revising for an hour may experience one cold start and dozens of warm turns.

Keeping the recognizer loaded can reduce repeated startup delay. It also holds memory while idle. On a laptop, that memory may compete with the answer model. Measure the combined system. A faster transcript can still lead to slower first audio if the answer model must reload.

An idle timeout gives you a third option. Keep the recognizer warm during a study session and release it after inactivity. Choose the timeout from observed gaps between questions and local memory pressure. Avoid keeping the microphone open merely to keep model weights resident.

These three illustrative observations are enough to expose a possible cold-start effect. They are far too few to claim a reliable tail percentile. Collect more representative turns before publishing a performance claim.

Checked: 15 December 2026. The [whisper.cpp project](https://github.com/ggml-org/whisper.cpp), [CLI options](https://github.com/ggml-org/whisper.cpp/blob/master/examples/cli/cli.cpp), [eSpeak NG manual](https://github.com/espeak-ng/espeak-ng/blob/master/src/espeak-ng.1.ronn) and [Python wave module](https://docs.python.org/3.12/library/wave.html) describe the local interfaces.

## What goes wrong

### The first word disappears

Speech detection starts after the first consonant. Keep a short pre-roll buffer and inspect recordings made under realistic room conditions. Push-to-talk can remove this source of uncertainty during initial integration.

### The agent answers twice

A partial transcript and a final transcript both start independent jobs. Mark partial events explicitly. Permit only one final submission per turn and discard obsolete work.

### The agent interrupts itself

The microphone hears the speaker. Test with headphones, separate input and output events and evaluate echo handling before enabling hands-free use.

### The measured response time looks impossible

The timer starts after recognition or ends at the first text token. Record the chosen start and finish events. Keep first audio, completed playback and interruption delay as separate measurements.

### A source changes while the old answer plays

The display accepted a stale callback from another turn. Bind both the source card and audio chunks to the active turn. Clear obsolete presentation state when a new request begins.

## Interview corner

**Why start with push-to-talk?**

It gives you a clear utterance boundary. You can isolate recognition, retrieval and playback failures before adding endpoint detection and acoustic feedback problems.

**How do you prevent an old answer from speaking?**

Assign a new turn identity immediately, cancel obsolete work and flush controllable audio buffers. Check each arriving chunk against the active turn before playback.

**How do you know which stage to optimize?**

Measure a timeline for complete turns. Identify work that actually delays first audible output. Check accuracy and interruption behaviour after each change.

## Shelf step

Connect the finalized transcript to the same question handler used by your text interface. Preserve the authenticated reader, existing model budget and citation validation. Turn an accepted answer into a short spoken sentence and a visible source card. Keep the original evidence available for inspection.

Your MCP server and speech interface can share the same underlying reading service. They do not need to call each other. Use a separate MCP client during verification to open the source cited by the voice interface. Compare the excerpt and document revision. This checks whether both entry points lead to the same evidence.

For the v5 demonstration, begin with a public note. Ask the checkpoint question by voice, hear the answer and open the citation from another client. Then interrupt an answer and ask about another topic. Confirm that no old speech or citation replaces the new one. Keep the recorded evidence and the limitations with your project.

Part 8 takes the next engineering step. When a run fails, you will want to locate the responsible stage, see its cost and turn the incident into a repeatable evaluation. The identifiers, outcomes and timing boundaries you introduced here give that future work a starting point.

## Recap

- Inspect the transcript before blaming retrieval or generation.
- Distinguish detected speech from a completed thought.
- Carry turn ownership through text, audio and visible citations.
- Measure first audible output separately from completed playback.
- Share a verified reading service across spoken and MCP entry points.

## Workbook pointer

Exercises: Workbook 7, Chapter 8.
