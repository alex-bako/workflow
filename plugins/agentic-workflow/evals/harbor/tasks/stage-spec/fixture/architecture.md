D1 The lists service checks owner access on every archive. Use one atomic write.
Return 403 to a non-owner. On failure roll back and allow retry without duplicates.
