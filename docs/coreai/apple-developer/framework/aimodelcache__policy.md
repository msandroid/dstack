# AIModelCache.Policy

*Structure* — <https://developer.apple.com/documentation/coreai/aimodelcache/policy>

A policy that controls when the system purges specialized assets from a cache.

```swift
struct Policy
```

### Overview

Defines the conditions under which the system may purge specialized assets in an [AIModelCache](https://developer.apple.com/documentation/coreai/aimodelcache).

> **Note:** Regardless of policy, the system always purges assets when the OS updates, as specialized assets are OS-version specific.

## Using preset policies

- [default](https://developer.apple.com/documentation/coreai/aimodelcache/policy/default) — A policy that marks specialized assets as purgeable.
- [persistent](https://developer.apple.com/documentation/coreai/aimodelcache/policy/persistent) — A policy that prevents automatic purging of specialized assets.

## Creating a custom policy

- [init(purgeConditions:)](https://developer.apple.com/documentation/coreai/aimodelcache/policy/init(purgeconditions:)) — Creates a policy with the specified purge conditions.

## Inspecting a policy

- [purgeConditions](https://developer.apple.com/documentation/coreai/aimodelcache/policy/purgeconditions-swift.property) — The conditions under which the system may purge specialized assets.

## Describing purge conditions

- [AIModelCache.Policy.PurgeConditions](https://developer.apple.com/documentation/coreai/aimodelcache/policy/purgeconditions-swift.struct) — A set of conditions that determine when the system purges specialized assets.

## Conforms To

- [Decodable](https://developer.apple.com/documentation/swift/decodable) — A type that can decode itself from an external representation.
- [Encodable](https://developer.apple.com/documentation/swift/encodable) — A type that can encode itself to an external representation.
- [Equatable](https://developer.apple.com/documentation/swift/equatable) — A type that can be compared for value equality.
- [Hashable](https://developer.apple.com/documentation/swift/hashable) — A type that can be hashed into a `Hasher` to produce an integer hash value.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.
