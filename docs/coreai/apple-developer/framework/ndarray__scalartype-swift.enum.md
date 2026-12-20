# NDArray.ScalarType

*Enumeration* — <https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum>

The possible scalar types.

```swift
enum ScalarType
```

## Defining floating-point types

- [NDArray.ScalarType.float16](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/float16) — A 16-bit floating-point type.
- [NDArray.ScalarType.float32](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/float32) — A 32-bit floating-point type.
- [NDArray.ScalarType.float64](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/float64) — A 64-bit floating-point type.
- [NDArray.ScalarType.bfloat16](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/bfloat16) — A 16-bit brain floating-point type.

## Defining 8-bit floating-point types

- [NDArray.ScalarType.float8e4m3fn](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/float8e4m3fn) — An 8-bit floating-point type with 4 exponent bits and 3 mantissa bits, without a sign bit.
- [NDArray.ScalarType.float8e5m2](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/float8e5m2) — An 8-bit floating-point type with 5 exponent bits and 2 mantissa bits.

## Defining 4- and 8-bit special floating-point types

- [NDArray.ScalarType.float4e2m1fn](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/float4e2m1fn) — A 4-bit floating-point type with 2 exponent bits and 1 mantissa bit.
- [NDArray.ScalarType.float8e8m0fn](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/float8e8m0fn) — An 8-bit floating-point type with 8 exponent bits and 0 mantissa bits, without a sign bit.

## Defining complex types

- [NDArray.ScalarType.cfloat16](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/cfloat16) — A 16-bit complex floating-point type.
- [NDArray.ScalarType.cfloat32](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/cfloat32) — A 32-bit complex floating-point type.
- [NDArray.ScalarType.cfloat64](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/cfloat64) — A 64-bit complex floating-point type.

## Defining standard integer types

- [NDArray.ScalarType.int8](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int8) — An 8-bit signed integer.
- [NDArray.ScalarType.int16](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int16) — A 16-bit signed integer.
- [NDArray.ScalarType.int32](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int32) — A 32-bit signed integer.
- [NDArray.ScalarType.int64](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int64) — A 64-bit signed integer.
- [NDArray.ScalarType.int128](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int128) — A 128-bit signed integer.

## Defining standard unsigned integer types

- [NDArray.ScalarType.uint8](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint8) — An 8-bit unsigned integer.
- [NDArray.ScalarType.uint16](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint16) — A 16-bit unsigned integer.
- [NDArray.ScalarType.uint32](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint32) — A 32-bit unsigned integer.
- [NDArray.ScalarType.uint64](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint64) — A 64-bit unsigned integer.
- [NDArray.ScalarType.uint128](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint128) — A 128-bit unsigned integer.

## Defining sub-byte signed integer types

- [NDArray.ScalarType.int2](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int2) — A 2-bit signed integer.
- [NDArray.ScalarType.int3](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int3) — A 3-bit signed integer.
- [NDArray.ScalarType.int4](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int4) — A 4-bit signed integer.
- [NDArray.ScalarType.int5](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int5) — A 5-bit signed integer.
- [NDArray.ScalarType.int6](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int6) — A 6-bit signed integer.
- [NDArray.ScalarType.int7](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/int7) — A 7-bit signed integer.

## Defining sub-byte unsigned integer types

- [NDArray.ScalarType.uint1](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint1) — A 1-bit unsigned integer.
- [NDArray.ScalarType.uint2](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint2) — A 2-bit unsigned integer.
- [NDArray.ScalarType.uint3](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint3) — A 3-bit unsigned integer.
- [NDArray.ScalarType.uint4](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint4) — A 4-bit unsigned integer.
- [NDArray.ScalarType.uint5](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint5) — A 5-bit unsigned integer.
- [NDArray.ScalarType.uint6](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint6) — A 6-bit unsigned integer.
- [NDArray.ScalarType.uint7](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/uint7) — A 7-bit unsigned integer.

## Defining the boolean type

- [NDArray.ScalarType.bool](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum/bool) — A Boolean scalar.

## Conforms To

- [CaseIterable](https://developer.apple.com/documentation/swift/caseiterable) — A type that provides a collection of all of its values.
- [Equatable](https://developer.apple.com/documentation/swift/equatable) — A type that can be compared for value equality.
- [Hashable](https://developer.apple.com/documentation/swift/hashable) — A type that can be hashed into a `Hasher` to produce an integer hash value.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.
