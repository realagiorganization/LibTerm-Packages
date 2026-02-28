Feature: LibTerm package repository
  The repository must provide installable package archives for LibTerm.

  Scenario: Repository includes package archives
    Given the repository root contains package zip files
    Then at least 1 package zip exists

  Scenario: Each package archive has a main module
    Given the repository root contains package zip files
    Then each package zip contains a main module matching the package name

  Scenario: Each package archive includes Python sources
    Given the repository root contains package zip files
    Then each package zip contains at least one Python source file
