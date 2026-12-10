// Package cache provides an in-process cache for Armorial profile lookups.
package cache

import "github.com/winnerproxy/winnerproxy/internal/hrpauth"

// ProfileCache is the interface the handler uses. The implementation
// is concurrency-safe.
type ProfileCache interface {
	// GetHAProfile returns the cached HRPAuth profile for uuid, or
	// (nil, false) on miss.
	GetHAProfile(uuid string) (*hrpauth.PlayerProfile, bool)
	// SetHAProfile stores p under uuid for the configured TTL.
	// Errors are non-fatal: callers should log and continue.
	SetHAProfile(uuid string, p *hrpauth.PlayerProfile) error
}
