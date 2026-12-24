# Libraries: bit32 to vector

Generated from Roblox creator-docs (CC BY 4.0), Studio 0.751.0.7511598. Names, signatures and tags only.

## bit32
https://create.roblox.com/docs/reference/engine/libraries/bit32

Functions:
- bit32.arshift(x: number, disp: number) -> number
- bit32.band(numbers: Tuple) -> number
- bit32.bnot(x: number) -> number
- bit32.bor(numbers: Tuple) -> number
- bit32.btest(numbers: Tuple) -> bool
- bit32.bxor(numbers: Tuple) -> number
- bit32.byteswap(x: number) -> number
- bit32.countlz(n: number) -> number
- bit32.countrz(n: number) -> number
- bit32.extract(n: number, field: number, width: number = 1) -> number
- bit32.replace(n: number, v: number, field: number, width: number = 1) -> number
- bit32.lrotate(x: number, disp: number) -> number
- bit32.lshift(x: number, disp: number) -> number
- bit32.rrotate(x: number, disp: number) -> number
- bit32.rshift(x: number, disp: number) -> number

## buffer
https://create.roblox.com/docs/reference/engine/libraries/buffer

Functions:
- buffer.create(size: number) -> buffer
- buffer.fromstring(str: string) -> buffer
- buffer.tostring(b: buffer) -> string
- buffer.len(b: buffer) -> number
- buffer.readbits(b: buffer, bitOffset: number, bitCount: number) -> number
- buffer.readi8(b: buffer, offset: number) -> number
- buffer.readu8(b: buffer, offset: number) -> number
- buffer.readi16(b: buffer, offset: number) -> number
- buffer.readu16(b: buffer, offset: number) -> number
- buffer.readi32(b: buffer, offset: number) -> number
- buffer.readu32(b: buffer, offset: number) -> number
- buffer.readf32(b: buffer, offset: number) -> number
- buffer.readvectorf32x2(b: buffer, offset: number) -> vector
- buffer.readvectorf32x3(b: buffer, offset: number) -> vector
- buffer.readf64(b: buffer, offset: number) -> number
- buffer.writebits(b: buffer, bitOffset: number, bitCount: number, value: number) -> ()
- buffer.writei8(b: buffer, offset: number, value: number) -> ()
- buffer.writeu8(b: buffer, offset: number, value: number) -> ()
- buffer.writei16(b: buffer, offset: number, value: number) -> ()
- buffer.writeu16(b: buffer, offset: number, value: number) -> ()
- buffer.writei32(b: buffer, offset: number, value: number) -> ()
- buffer.writeu32(b: buffer, offset: number, value: number) -> ()
- buffer.writef32(b: buffer, offset: number, value: number) -> ()
- buffer.writevectorf32x2(b: buffer, offset: number, value: vector) -> ()
- buffer.writevectorf32x3(b: buffer, offset: number, value: vector) -> ()
- buffer.writef64(b: buffer, offset: number, value: number) -> ()
- buffer.readstring(b: buffer, offset: number, count: number) -> string
- buffer.writestring(b: buffer, offset: number, value: string, count: number?) -> ()
- buffer.copy(target: buffer, targetOffset: number, source: buffer, sourceOffset: number? = 0, count: number?) -> ()
- buffer.fill(b: buffer, offset: number, value: number, count: number?) -> ()

## coroutine
https://create.roblox.com/docs/reference/engine/libraries/coroutine

Functions:
- coroutine.close(co: thread) -> (bool, Variant<string, void>)
- coroutine.create(f: function) -> thread
- coroutine.finally(co: thread, callback: Variant)
- coroutine.isyieldable() -> bool
- coroutine.resume(co: thread, ...: Variant) -> (bool, Variant<Tuple, string>)
- coroutine.running() -> thread
- coroutine.status(co: thread) -> string
- coroutine.wrap(f: function) -> function
- coroutine.yield(...: Tuple) -> Tuple<Variant>

## debug
https://create.roblox.com/docs/reference/engine/libraries/debug

Functions:
- debug.traceback(message: string, level: number = 1) -> string
- debug.traceback(thread: thread, message: string, level: number = 1) -> string
- debug.info(level: number, options: string) -> Tuple
- debug.info(function: function, options: string) -> Tuple
- debug.info(thread: thread, level: number, options: string) -> Tuple
- debug.profilebegin(label: string) -> ()
- debug.profileend() -> ()
- debug.getmemorycategory() -> string
- debug.setmemorycategory(tag: string) -> string
- debug.resetmemorycategory() -> ()
- debug.dumpcodesize() -> ()

## math
https://create.roblox.com/docs/reference/engine/libraries/math

Properties:
- e: number
- huge: number
- nan: number
- phi: number
- pi: number
- sqrt2: number
- tau: number

Functions:
- math.abs(x: number) -> number
- math.acos(x: number) -> number
- math.asin(x: number) -> number
- math.atan(x: number) -> number
- math.atan2(y: number, x: number) -> number
- math.ceil(x: number) -> int
- math.clamp(x: number, min: number, max: number) -> number
- math.cos(x: number) -> number
- math.cosh(x: number) -> number
- math.deg(x: number) -> number
- math.exp(x: number) -> number
- math.floor(x: number) -> int
- math.fmod(x: number, y: number) -> number
- math.frexp(x: number) -> (number, int)
- math.isfinite(x: number) -> boolean
- math.isinf(x: number) -> boolean
- math.isnan(x: number) -> boolean
- math.ldexp(x: number, e: int) -> number
- math.lerp(a: number, b: number, t: number) -> number
- math.log(x: number, base: number = 2.7182818) -> number
- math.log10(x: number) -> number
- math.map(x: number, inmin: number, inmax: number, outmin: number, outmax: number) -> number
- math.max(x: number, ...: number) -> number
- math.min(x: number, ...: number) -> number
- math.modf(x: number) -> (number, number)
- math.noise(x: number, y: number = 0, z: number = 0) -> number
- math.pow(x: number, y: number) -> number
- math.rad(x: number) -> number
- math.random(m: number, n: number) -> number
- math.randomseed(x: number) -> ()
- math.round(x: number) -> number
- math.sign(x: number) -> int
- math.sin(x: number) -> number
- math.sinh(x: number) -> number
- math.sqrt(x: number) -> number
- math.tan(x: number) -> number
- math.tanh(x: number) -> number

## os
https://create.roblox.com/docs/reference/engine/libraries/os

Functions:
- os.clock() -> double
- os.date(formatString: string, time: int) -> Dictionary
- os.difftime(t2: int, t1: int) -> int
- os.time(time: table = UTC time) -> int

## string
https://create.roblox.com/docs/reference/engine/libraries/string

Functions:
- string.byte(s: string, i: number = 1, j: number = i) -> int
- string.char(...: int) -> string
- string.find(s: string, pattern: string, init: number = 1, plain: bool = false) -> (number, number)
- string.format(formatstring: string, ...: string) -> string
- string.gmatch(s: string, pattern: string) -> function
- string.gsub(s: string, pattern: string, replacement: Variant, n: number) -> (string, number)
- string.len(s: string) -> int
- string.lower(s: string) -> string
- string.match(s: string, pattern: string, init: number = 1) -> string
- string.pack(format: string, ...: Variant) -> string
- string.packsize(format: string) -> number
- string.rep(s: string, n: int) -> string
- string.reverse(s: string) -> string
- string.split(s: string, separator: string = ,) -> table
- string.sub(s: string, i: int = 1, j: int = -1) -> string
- string.unpack(format: string, data: string, readStart: number = 1) -> Tuple
- string.upper(s: string) -> string

## table
https://create.roblox.com/docs/reference/engine/libraries/table

Functions:
- table.clear(table: table) -> ()
- table.clone(t: table) -> table
- table.concat(t: Array, sep: string, i: int = 1, j: int) -> string
- table.create(count: number, value: Variant) -> table
- table.find(haystack: table, needle: Variant, init: number) -> Variant
- table.foreach(t: table, f: function) -> ()  [deprecated]
- table.foreachi(t: Array, f: function) -> ()  [deprecated]
- table.freeze(t: table) -> table
- table.getn(t: Array) -> number  [deprecated]
- table.insert(t: Array, pos: number, value: Variant) -> ()
- table.insert(t: Array, value: Variant) -> ()
- table.isfrozen(t: table) -> bool
- table.maxn(t: table) -> number
- table.move(src: table, a: number, b: number, t: number, dst: table = src) -> table
- table.pack(values...: Variant) -> table
- table.remove(t: Array, pos: number) -> Variant
- table.sort(t: Array, comp: function = nil) -> ()
- table.unpack(list: table, i: number = 1, j: number = #list) -> Tuple

## task
https://create.roblox.com/docs/reference/engine/libraries/task

Functions:
- task.spawn(functionOrThread: function | thread, ...: Variant) -> thread
- task.defer(functionOrThread: function | thread, ...: Variant) -> thread
- task.delay(duration: number, functionOrThread: function | thread, ...: Variant) -> thread
- task.desynchronize() -> ()
- task.synchronize() -> ()
- task.wait(duration: number = 0) -> number
- task.cancel(thread: thread) -> ()

## utf8
https://create.roblox.com/docs/reference/engine/libraries/utf8

Properties:
- charpattern: string

Functions:
- utf8.char(codepoints: Tuple<int>) -> string
- utf8.codes(str: string) -> (function, string, int)
- utf8.codepoint(str: string, i: int = 1, j: int = i) -> Tuple<int>
- utf8.len(s: string, i: int = 1, j: int = -1) -> int
- utf8.offset(s: string, n: int, i: int = 1) -> int?
- utf8.graphemes(str: string, i: number, j: number) -> function
- utf8.nfcnormalize(str: string) -> string
- utf8.nfdnormalize(str: string) -> string

## vector
https://create.roblox.com/docs/reference/engine/libraries/vector

Properties:
- zero: vector
- one: vector

Functions:
- vector.create(x: number, y: number, z: number) -> vector
- vector.magnitude(vec: vector) -> number
- vector.normalize(vec: vector) -> vector
- vector.cross(vec1: vector, vec2: vector) -> vector
- vector.dot(vec1: vector, vec2: vector) -> number
- vector.angle(vec1: vector, vec2: vector, axis: vector?) -> number
- vector.floor(vec: vector) -> vector
- vector.ceil(vec: vector) -> vector
- vector.abs(vec: vector) -> vector
- vector.sign(vec: vector) -> vector
- vector.clamp(vec: vector, min: vector, max: vector) -> vector
- vector.lerp(vec1: vector, vec2: vector, alpha: number) -> vector
- vector.max(...: vector) -> vector
- vector.min(...: vector) -> vector
