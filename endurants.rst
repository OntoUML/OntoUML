Profile Elements for Modeling Endurants
=======================================

Class Stereotypes
-----------------

.. figure:: diagrams/profile/endurant-classes.svg
   :align: center

   Fragment of the OntoUML Profile that defines class stereotypes for modeling endurants.


.. list-table:: Stereotype meta-properties and property restrictions.
   :header-rows: 1

   * - **Stereotype**
     - **Rigidity**
     - **Sortality**
     - **``restrictedTo``**
     - **``order``**
     - **``isAbstract``**

   * - «kind»
     - Rigid
     - Ultimate Sortal
     - exactly ``FUNCTIONAL_COMPLEX``
     - ``1``
     - –

   * - «collective»
     - Rigid
     - Ultimate Sortal
     - exactly ``COLLECTIVE``
     - ``1``
     - –

   * - «quantity»
     - Rigid
     - Ultimate Sortal
     - exactly ``QUANTITY``
     - ``1``
     - –

   * - «relator»
     - Rigid
     - Ultimate Sortal
     - exactly ``RELATOR``
     - ``1``
     - –

   * - «intrinsicMode»
     - Rigid
     - Ultimate Sortal
     - non-empty subset of ``INTRINSIC_MODE``, ``EXTRINSIC_MODE``
     - ``1``
     - –

   * - «extrinsicMode»
     - Rigid
     - Ultimate Sortal
     - non-empty subset of ``INTRINSIC_MODE``, ``EXTRINSIC_MODE``
     - ``1``
     - –

   * - «quality»
     - Rigid
     - Ultimate Sortal
     - exactly ``QUALITY``
     - ``1``
     - –

   * - «subkind»
     - Rigid
     - Subordinate Sortal
     - any single ``OntologicalNature``
     - any order
     - –

   * - «role»
     - Anti-rigid
     - Subordinate Sortal
     - any single ``OntologicalNature`` except ``EVENT``, ``ABSTRACT``
     - any order
     - –

   * - «phase»
     - Anti-rigid
     - Subordinate Sortal
     - any single ``OntologicalNature`` except ``EVENT``, ``ABSTRACT``
     - any order
     - –

   * - «category»
     - Rigid
     - Non-Sortal
     - non-empty subset of ``OntologicalNature``
     - any order
     - ``true``

   * - «roleMixin»
     - Anti-rigid
     - Non-Sortal
     - non-empty subset of ``OntologicalNature``
     - any order
     - ``true``

   * - «phaseMixin»
     - Anti-rigid
     - Non-Sortal
     - non-empty subset of ``OntologicalNature``
     - any order
     - ``true``

   * - «mixin»
     - Semi-rigid
     - Non-Sortal
     - non-empty subset of ``OntologicalNature``
     - any order
     - ``true``

OntoUMLClass
~~~~~~~~~~~~

The supertype of all OntoUML stereotypes defined in this profile. It defines three meta-properties, namely restrictedTo, order, and isPowertype.

Most stereotypes restrict the possible values one can assign to these meta-properties.

restrictedTo
^^^^^^^^^^^^

Determines the possible ontological natures of the entities in the extension of the decorated class, namely whether they are functional complexes, relators, modes, etc. It is used particularly for NonSortal classes, whose instances may belong to different ontological categories. Its possible values are enumerated in the ``Ontological Nature`` enum, which includes:

- ``FUNCTIONAL_COMPLEX``

- ``COLLECTIVE``

- ``QUANTITY``

- ``RELATOR``

- ``INTRINSIC_MODE``

- ``EXTRINSIC_MODE``

- ``QUALITY``

- ``EVENT``

- ``SITUATION``

- ``TYPE``

- ``ABSTRACT``

This specification makes named references to certain subsets of these ontological natures, namely:

- The **substantial nature** set refers to ``FUNCTIONAL_COMPLEX, COLLECTIVE, QUANTITY``

- The **endurant nature** set refers to the union of the substantial nature set and ``RELATOR, INTRINSIC_MODE, EXTRINSIC_MODE, QUALITY, TYPE``

- The **concrete individual nature** set refers to union of the endurant nature set and ``EVENT, SITUATION``.

order
^^^^^

An unlimited natural number that determines the classification level (i.e., the order) of the decorated class in a multi-level classification scheme. OntoUML classes that do not include the value ``OntologicalNature::TYPE`` in the assignment of ``restrictedTo`` are first-order classes, i.e., classes that exclusively classify individuals (e.g., *Person* as a classifier for *Bob* and *Eva*, or *Meeting* as the classifier for *the meeting that occurred yesterday*). These classes must have meta-property ``order`` set to ``1``. The other classes, referred to as higher-order classes, have their representation and constraints detailed below.

isPowertype
^^^^^^^^^^^

A boolean that determines how a higher-order type applies to its instances. OntoUML classes that do not include the value ``OntologicalNature::TYPE`` in the assignment of ``restrictedTo`` are first-order classes, i.e., classes that exclusively classify individuals (e.g., *Person* as a classifier for *Bob* and *Eva*, or *Meeting* as the classifier for *the meeting that occurred yesterday*). These classes must have meta-property ``isPowertype`` set to ``false``. The other classes, referred to as higher-order classes, have their representation and constraints detailed below.

Constraints
^^^^^^^^^^^

Every class in an OntoUML model must be decorated with at least one stereotype defined in this profile.

.. code-block:: text

   context Class
   inv classesMustHaveExactlyOneStereotype:
       Sequence{
           self.oclIsKindOf(kind),
           self.oclIsKindOf(collective),
           self.oclIsKindOf(quantity),
           self.oclIsKindOf(relator),
           self.oclIsKindOf(quality),
           self.oclIsKindOf(mode),
           self.oclIsKindOf(subkind),
           self.oclIsKindOf(role),
           self.oclIsKindOf(phase),
           self.oclIsKindOf(historicalRole),
           self.oclIsKindOf(category),
           self.oclIsKindOf(mixin),
           self.oclIsKindOf(roleMixin),
           self.oclIsKindOf(phaseMixin),
           self.oclIsKindOf(historicalRoleMixin),
           self.oclIsKindOf(event),
           self.oclIsKindOf(situation),
           self.oclIsKindOf(type),
           self.oclIsKindOf(abstract)
       }->select(x | x = true)->size() = 1

No OntoUML class can be restricted to a set of ontological natures not included in the set of natures restricted by one of its parents.

.. code-block:: text

   context Generalization
   inv restrictionCompatibleSpecialization:
     (
       self.general.oclIsKindOf(OntoUMLClass)
       and
       self.specific.oclIsKindOf(OntoUMLClass)
     )
     implies
     (
       let superclassRestrictions : Collection(String) = 
           self.general.oclAsType(OntoUMLClass).restrictedTo->collect(toString()) in
       let subclassRestrictions : Collection(String) = 
           self.specific.oclAsType(OntoUMLClass).restrictedTo->collect(toString()) in 
       superclassRestrictions->includesAll(subclassRestrictions)
     )

Every class that does not include types among its instances (i.e., ``restrictedTo`` does not include the value ``OntologicalNature::TYPE``) must have ``order`` set to ``1`` and ``isPowertype`` set to ``false``.

.. code-block:: text

   context OntoUMLClass
   inv nonTypeClassesHaveOrderOneAndPowertypeFalse:
       not self.restrictedTo->exists(n | n = OntologicalNature::TYPE)
       implies
       (self.order = 1 and self.isPowertype = false)

Sortal
~~~~~~

An OntoUML class whose instances carry or supply a uniform principle of identity.

Typical examples include the classes *Person*, *Child*, and *Student*.

Sortals can be split into ultimate sortals, when they supply a principle of identity to their instances, and **subordinate sortals**, when they do not. Subordinate sortal stereotypes include: «subkind», «phase», «role», and «historicalRole».

Constraints
^^^^^^^^^^^

Every class decorated with a sortal stereotype must be restricted to a single ontological nature.

.. code-block:: text

   context Sortal
   inv restrictedToSingleNature:
       self.restrictedTo->size() = 1

Every class decorated with a subordinate sortal stereotype must specialize a unique class decorated with an ultimate sortal stereotype.

.. code-block:: text

   context Sortal
   inv sortalMustSpecializeUltimateSortal:
       not self.oclIsKindOf(UltimateSortal)
       implies (
           let ancestors : Set(Classifier) =
               self.general->closure(c | c.general) in
           ancestors->select(a | a.oclIsKindOf(UltimateSortal))->size() = 1
       )

NonSortal
~~~~~~~~~

An OntoUML class whose instances do not carry a uniform principle of identity.

An instance of NonSortal classifies entities that follow principles of identity provided by different sortals.

Examples include the classes *PhysicalObject*, *Agent*, *FemaleAnimal*, *LivingAnimal*, *MusicalArtist*, and *Customer*.

Constraints
^^^^^^^^^^^

Classes decorated with non-sortal stereotypes must be abstract.

.. code-block:: text

   context NonSortal
   inv nonSortalMustBeAbstract:
       self.isAbstract = true

Classes decorated with non-sortal stereotypes cannot specialize classes decorated with sortal stereotypes.

.. code-block:: text

   context NonSortal
   inv nonSortalCantSpecializeSortal:
       not self.general->exists(g |
           g.oclIsKindOf(Sortal)
       )

Given a class N decorated with a non-sortal stereotype, there must be a class S decorated with a sortal stereotype that specializes N, or specializes a non-sortal supertype common to both N and S.

.. code-block:: text

   context NonSortal
   inv nonSortalMustHaveSortalSpecialization:
       let mine : Set(Classifier) =
           self.general->closure(c | c.general) in
       Class.allInstances()->exists(s |
           s.oclIsKindOf(Sortal)
           and s.general->closure(c | c.general)->exists(x |
               x = self
               or (mine->includes(x) and x.oclIsKindOf(NonSortal))
           )
       )

Rigid Sortal
~~~~~~~~~~~~

A sortal that classifies its instances necessarily, i.e., in all possible circumstances in which those instances exist.

Examples of rigid sortals include the classes *Person*, *Car*, *Station Wagon*, *Tree*, *Oak*, and *Rental Contract*.

See the rigid definition below.

Constraints
^^^^^^^^^^^

A class decorated with a RigidSortal stereotype cannot specialize a class decorated with an AntiRigidSortal or AntiRigidNonSortal stereotype.

The following figure presents counterexamples that violate the constraint ``rigidSortalCantSpecializeAntiRigid`` by *Person* specializing *Child*, and *Marriage* specializing *LegalMarriage*.

.. figure:: diagrams/rigid-sortal.svg
   :align: center

   Examples of violations of the rigid sortal constraint.

.. code-block:: text

   context RigidSortal 
   inv rigidSortalCantSpecializeAntiRigid:
       not self.general->exists(c | 
           c.oclIsKindOf(AntiRigidSortal) or c.oclIsKindOf(AntiRigidNonSortal)
       )

UltimateSortal
~~~~~~~~~~~~~~

A rigid sortal that supplies a principle of identity to its instances.

Examples include the classes *Person*, *House*, *Car*, *Marriage*, *Weight*, and *Headache*.

Constraints
^^^^^^^^^^^

A class decorated with an UltimateSortal stereotype must be restricted to a unique ontological nature.

.. code-block:: text

   context UltimateSortal
   inv ultimateSortalUniqueNatureRestriction:
       self.restrictedTo->size() = 1

A class decorated with an UltimateSortal stereotype cannot specialize another class decorated with a Sortal stereotype.

.. code-block:: text

   context UltimateSortal 
   inv ultimateSortalCantSpecializeAnotherSortal:
       not self.general->exists(c | c.oclIsKindOf(Sortal))

The following figure presents counterexamples that violate the constraint ``ultimateSortalCantSpecializeAnotherSortal`` by *Person* specializing
*Organization*, and *Intention* specializing *Agreement* and *Status*.

.. figure:: diagrams/ultimate-sortal.svg
   :align: center

   Examples of violations of the UltimateSortal constraint.

FirstOrderUltimateSortal
~~~~~~~~~~~~~~~~~~~~~~~~

An ultimate sortal whose instances are individuals.

Examples include the classes *Person*, *House*, *Car*, *Marriage*, *Weight*, and *Headache*.

Constraints
^^^^^^^^^^^

A class decorated as «kind» must have order 1.

.. code-block:: text

   context FirstOrderUltimateSortal
   inv isFirstOrder:
       self.order = 1

AntiRigidSortal
~~~~~~~~~~~~~~~

A sortal that classifies its instances contingently, i.e., in some circumstances but not in others.

Typical examples are the classes *Child*, *Employee*, *Healthy Dog*, and *Endangered Species*.

See the anti-rigid definition below.

Constraints
^^^^^^^^^^^

An anti-rigid sortal class cannot specialize a class whose extension can include events or abstract individuals.

.. code-block:: text

   context AntiRigidSortal
   inv antiRigidSortalCannotSpecializeAbstractOrEvent:
       not self.general->exists(g |
           g.oclIsKindOf(OntoUMLClass) and
           g.oclAsType(OntoUMLClass).restrictedTo->exists(n | n = OntologicalNature::ABSTRACT or n = OntologicalNature::EVENT)
       )

Derivations
^^^^^^^^^^^

The ``restrictedTo`` value of an anti-rigid sortal class is derived from the ``restrictedTo`` values of its parents.

AntiRigidNonSortal
~~~~~~~~~~~~~~~~~~

A non-sortal whose instances instantiate it contingently, i.e., in some circumstances but not in others.

Typical examples include the classes *LivingAnimal*, *InfantAnimal*, and *Customer*.

Constraints
^^^^^^^^^^^

An anti-rigid non-sortal class cannot specialize a class whose extension can include events or abstract individuals.

.. code-block:: text

   context AntiRigidNonSortal
   inv antiRigidNonSortalCannotSpecializeAbstractOrEvent:
       not self.general->exists(g |
           g.oclIsKindOf(OntoUMLClass) and
           g.oclAsType(OntoUMLClass).restrictedTo->exists(n | n = OntologicalNature::ABSTRACT)
       )

«kind»
~~~~~~

A class stereotyped as «kind» is a type whose instances are mereologically simple substantials or functional complexes (integral wholes whose parts play differentiated functional roles with respect to the whole).

Examples of kinds include the classes *Person*, *Car*, and *Organization*. *Car* is included among these examples because it is composed of parts that make distinct contributions to the functioning of the whole. Its engine or motor generates power, its wheels enable movement, its brakes support controlled deceleration, and its steering system allows direction control.

To increase the legibility of OntoUML models, the names of some stereotypes abbreviate their corresponding UFO categories. The stereotype «kind» is used as a shorthand for «functionalComplexKind», reflecting that functional complex kinds are the most common and widely used kinds in OntoUML models. A similar abbreviation is adopted for the sibling stereotypes «collective», «quantity», «relator», «intrinsicMode», «extrinsicMode», and «quality», which omit the suffix “Kind” and stand for «collectiveKind», «quantityKind», «relatorKind», «modeKind», and «qualityKind», respectively. These stereotypes should not be confused with first-order UFO categories such as «category» Functional Complex, «category» Collective, «category» Quantity, «category» Relator, «category» Mode, and «category» Quality. For example, while «category» Relator is a first-order type whose instances are particular relators, the «relator» stereotype denotes a second-order type whose instances are rigid first-order types that provide identity conditions for their own instances.

.. figure:: diagrams/kind.svg
   :align: center

   Examples of classes categorized as «kind».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «kind» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «kind» class can be specialized by classes decorated with any of:
«subkind», «role», «historicalRole», «phase».

Constraints
^^^^^^^^^^^

A class decorated as «kind» must have its ontological nature restricted to functional complex.

.. code-block:: text

   context kind
   inv kindRestrictedToFunctionalComplex:
       self.restrictedTo->notEmpty()
       and self.restrictedTo->forAll(n | n = OntologicalNature::FUNCTIONAL_COMPLEX)

«collective»
~~~~~~~~~~~~

A class stereotyped as «collective» is a whose instances are collectives (integral wholes whose parts play the same role with respect to the whole).

Examples include the classes *Deck of Cards*, *Brick Pile*, and *Visitor Group*.

Sometimes, people use the same natural language term to denote either a collective or a functional complex. For example, ``Band`` should be modeled as a «collective» if its parts are understood uniformly as band members or musicians. However, it should be modeled as a «kind» if it is understood as an organized system whose parts perform distinct functions, such as singer, guitarist, drummer, and bassist. Thus, the choice depends on whether the parts are treated as role-uniform members or as functionally differentiated components. See an in-depth discussion in

.. container:: figure-pair

   .. figure:: diagrams/collective-deck.svg
      :align: center

      Example of a class categorized as «collective».

   .. figure:: diagrams/collective-examples.svg
      :align: center

      Classes categorized as «collective».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «collective» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «collective» class can be specialized by classes decorated with any of:
«subkind», «role», «historicalRole», «phase».

Constraints
^^^^^^^^^^^

A class decorated as «collective» must have its ontological nature restricted to ``OntologicalNature::COLLECTIVE``.

.. code-block:: text

   context collective
   inv collectiveRestrictedTo:
       self.restrictedTo->notEmpty()
       and self.restrictedTo->forAll(n | n = OntologicalNature::COLLECTIVE)

«quantity»
~~~~~~~~~~

A class stereotyped as «quantity» is a whose instances are maximal portions of matter or stuff unified by topological connectedness.

Examples include the classes *Amount of Water*, *Lump of Clay*, and *Pile of Sand*.

Quantities exhibit homeomerity: their parts are portions of the same kind of matter or stuff as the whole. Thus, when an amount of sand is divided, the resulting parts are themselves amounts of sand; when a portion of water is taken from a larger portion of water, it is still a portion of water. This does not mean that the parts are identical to the original whole, but that they fall under the same matter-kind.

.. figure:: diagrams/quantity.svg
   :align: center

   Examples of «quantity» classes.

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «quantity» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «quantity» class can be specialized by classes decorated with any of:
«subkind», «role», «historicalRole», «phase».

Constraints
^^^^^^^^^^^

A class decorated as «quantity» must have its ontological nature restricted to ``OntologicalNature::QUANTITY``.

.. code-block:: text

   context quantity
   inv quantityRestrictedTo:
       self.restrictedTo->notEmpty()
       and self.restrictedTo->forAll(n | n = OntologicalNature::QUANTITY)

«relator»
~~~~~~~~~

A class stereotyped as «relator» is a type whose instances are extrinsic aspects that are existentially dependent on two or more endurants.

Examples include *Marriage*, *Employment*, and *Presidential Mandate*: a marriage existentially depends on two *Spouses*, an employment on an *Employee* and an *Employer*, and a presidential mandate on a *President* and a *Country*.

.. figure:: diagrams/relator-employment.svg
   :align: center

   An example of a «relator» class.

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «relator» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «relator» class can be specialized by classes decorated with any of:
«subkind», «role», «historicalRole», «phase».

Constraints
^^^^^^^^^^^

A class decorated as «relator» must have its ontological nature restricted to ``OntologicalNature::RELATOR``.

.. code-block:: text

   context relator
   inv relatorRestrictedToRelator:
       self.restrictedTo->notEmpty()
       and self.restrictedTo->forAll(n | n = OntologicalNature::RELATOR)

«intrinsicMode»
~~~~~~~~~~~~~~~

A class stereotyped as «intrinsicMode» is a whose instances are aspects that inhere in a bearer, are not directly measurable in a quality structure, and do not existentially depend on any entity independent of that bearer.

Examples include *Courage*, whose instances each inhere in a *Person*; *Fragility*, whose instances each inhere in a *Glass*; and *Magnetic Attraction Disposition*, whose instances each inhere in a *Magnet*.

.. container:: figure-pair

   .. figure:: diagrams/intrinsic-mode-courage.svg
      :align: center

      Example of a class categorized as «intrinsicMode».

   .. figure:: diagrams/intrinsic-mode.svg
      :align: center

      Examples of «intrinsicMode» classes.

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

An «intrinsicMode» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

An «intrinsicMode» class can be specialized by classes decorated with any of:
«subkind», «role», «historicalRole», «phase».

Constraints
^^^^^^^^^^^

The ontological nature of an «intrinsicMode» class must be ``OntologicalNature::INTRINSIC_MODE``.

.. code-block:: text

   context intrinsicMode
   inv intrinsicModeRestrictedTo:
       self.restrictedTo->notEmpty()
       and self.restrictedTo->forAll(n | n = OntologicalNature::INTRINSIC_MODE)

«extrinsicMode»
~~~~~~~~~~~~~~~

A class stereotyped as «extrinsicMode» is a whose instances are aspects that inhere in a bearer, are not directly measurable in a quality structure, and existentially depend on at least one entity independent of that bearer.

Examples include *Love*, whose instances each inhere in a *Person* and externally depend on another; *Employment Commitment*, whose instances each inhere in an *Employee* and externally depend on an *Employer*; and *Insurance Claim*, whose instances each inhere in a *Policy Holder* and externally depend on an *Insurer*.

.. container:: figure-pair

   .. figure:: diagrams/extrinsic-mode-love.svg
      :align: center

      Example of a class categorized as «extrinsicMode».

   .. figure:: diagrams/extrinsic-mode.svg
      :align: center

      Examples of «extrinsicMode» classes.

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

An «extrinsicMode» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

An «extrinsicMode» class can be specialized by classes decorated with any of:
«subkind», «role», «historicalRole», «phase».

Constraints
^^^^^^^^^^^

The ontological nature of an «extrinsicMode» class must be ``OntologicalNature::EXTRINSIC_MODE``.

.. code-block:: text

   context extrinsicMode
   inv extrinsicModeRestrictedTo:
       self.restrictedTo->notEmpty()
       and self.restrictedTo->forAll(n | n = OntologicalNature::EXTRINSIC_MODE)

«quality»
~~~~~~~~~

A class stereotyped as «quality» is a whose instances are aspects that inhere in a bearer and are measurable through their projection into quality structures.

A quality structure delimits the possible values that qualities of a given type may take. In OntoUML, these structures are represented by datatypes or enumerations. For example, an object’s *Color* may be projected into an HSV color structure, an RGB color structure, or a simple enumeration such as *Red*, *Green*, and *Blue*. Similarly, a body’s *Temperature* may be projected into data types representing Celsius, Fahrenheit, or Kelvin scales.

.. container:: figure-pair

   .. figure:: diagrams/quality-weight.svg
      :align: center

      Example of a class categorized as «quality».

   .. figure:: diagrams/quality-examples.svg
      :align: center

      Classes categorized as «quality».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «quality» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «quality» class can be specialized by classes decorated with any of:
«subkind», «role», «historicalRole», «phase».

Constraints
^^^^^^^^^^^

The ontological nature of a «quality» class must be ``OntologicalNature::QUALITY``.

.. code-block:: text

   context quality
   inv qualityRestrictedToQuality:
       self.restrictedTo->notEmpty()
       and self.restrictedTo->forAll(n | n = OntologicalNature::QUALITY)

«subkind»
~~~~~~~~~

A class stereotyped as «subkind» is a type that specializes a unique from which it inherits its identity principle.

Examples of subkinds include:

- *Nonprofit Organization*, which inherits its identity principle from the «kind» *Organization*;

- *Insurance Contract*, which inherits from the «relator» *Contract*;

- *Teroldego Wine*, which inherits from the «quantity» *Wine*;

- *Chamber Choir*, which inherits from the «collective» *Choir*;

- *Cognitive Ability*, which inherits from the «intrinsicMode» *Ability*;

- *Football Match*, which inherits from the «event» *Match*; and

- *Animal Species*, which inherits from the «type» *Species*.

.. container:: figure-pair

   .. figure:: diagrams/subkind-examples.svg
      :align: center

      Example of a class categorized as «subkind».

   .. figure:: diagrams/subkind-pair.svg
      :align: center

      Examples of «subkind» classes.

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «subkind» class can specialize classes decorated with any of:
«kind», «collective», «quantity», «relator», «instrinsicMode»,
«exstrinsicMode», «quality», «abstract», «event», «situation», «type», «subkind», «category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «subkind» class can be specialized by classes decorated with any of:
«subkind», «role», «historicalRole», «phase».

Constraints
^^^^^^^^^^^

The ``restrictedTo`` value of a class decorated with «subkind» is derived from the ``restrictedTo`` values of its parents.

«role»
~~~~~~

A class stereotyped as «role» is an type that specializes a unique and classifies entities contingently in virtue of relational conditions.

A role applies to an individual only while the relevant relational condition holds. For example, a person may be classified as an *Employee* while participating in an employment relationship and may later cease to be so while preserving their identity as a person. Other examples include *Visa-Supporting Contract*, which classifies contracts in the scope of visa applications, and *Protected Species*, which classifies species in the scope of conservation agreements.

.. container:: figure-pair

   .. figure:: diagrams/role-employee.svg
      :align: center

      Example of «role» classes.

   .. figure:: diagrams/role-examples.svg
      :align: center

      Examples of «role» classes.

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «role» class can specialize classes decorated with any of:
«kind», «collective», «quantity», «relator», «instrinsicMode»,
«exstrinsicMode», «quality», «situation», «type», «subkind», «role», «historicalRole», «phase», «category», «mixin», «roleMixin», «historicalRoleMixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «role» class can be specialized by classes decorated with any of:
«role», «historicalRole».

«phase»
~~~~~~~

A class stereotyped as «phase» is an type that specializes a unique and classifies entities contingently in virtue of intrinsic conditions.

Phases are always defined in partitions, whose members capture alternative intrinsic conditions for individuals of the same. Examples include *Child*, *Teenager*, and *Adult*, which form an age-based partition of *Person*; *Draft Contract*, *Active Contract*, and *Expired Contract*, which form a lifecycle-status partition of *Contract*; and *Endangered Species* and *Least Concern Species*, which form a conservation-status partition of *Species*.

.. figure:: diagrams/phase.svg
   :align: center

   Example of a class categorized as «phase».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «phase» class can specialize classes decorated with any of:
«kind», «collective», «quantity», «relator», «instrinsicMode»,
«exstrinsicMode», «quality», «situation», «type», «subkind», «phase», «category», «mixin», «phaseMixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «phase» class can be specialized by classes decorated with any of:
«phase», «role».

Constraints
^^^^^^^^^^^

A «phase» class must be defined in a partition, i.e., a disjoint and complete generalization set containing at least two specializing classes decorated as «phase» and no specializing class decorated with another OntoUML class stereotype.

.. code-block:: text

   context phase
   inv phaseMustBeDefinedInPartition:
       self.generalization->exists(g |
           g.generalizationSet->exists(gs |
               gs.isDisjoint = true
               and gs.isCovering = true
               and gs.generalization->size() >= 2
               and gs.generalization->forAll(gp |
                   gp.specific.oclIsKindOf(phase)
               )
           )
       )

«category»
~~~~~~~~~~

A class stereotyped as «category» is a that is rigid.

Categories capture essential properties shared by entities that follow different identity principles. For example, *Physical Object* may classify persons, cars, and buildings; *Legal Relationship* may classify marriages, employments, and contracts; and *Economic Event* may classify purchases, payments, and deliveries.

.. figure:: diagrams/category.svg
   :align: center

   Example of a class categorized as «category».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «category» class can specialize classes decorated with any of: «category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «category» class can be specialized by classes decorated with any of:
«kind», «collective», «quantity», «relator», «intrinsicMode», «extrinsicMode», «quality», «abstract», «event», «situation», «type», «subkind», «role», «historicalRole», «phase», «category», «mixin», «roleMixin», «historicalRoleMixin», «phaseMixin».

Constraints
^^^^^^^^^^^

A class decorated with «category» cannot specialize a class decorated with an AntiRigidSortal or AntiRigidNonSortal stereotype.

.. code-block:: text

   context category
   inv categoryCantSpecializeAntiRigid:
       not self.general->exists(g |
           g.oclIsKindOf(AntiRigidSortal)
           or g.oclIsKindOf(AntiRigidNonSortal)
       )

«roleMixin»
~~~~~~~~~~~

A class stereotyped as «roleMixin» is an that classifies entities contingently in virtue of relational conditions.

A roleMixin applies only while the relevant relational condition holds. Examples include *Customer*, which may classify persons and organizations in the scope of purchases or service relations; *Insured Item*, which may classify cars, houses, and artworks in the scope of insurance contracts; and *Competitor*, which may classify persons, teams, horses, or dogs in the scope of competitions.

.. container:: figure-pair

   .. figure:: diagrams/role-mixin.svg
      :align: center

      Example of a class categorized as «roleMixin».

   .. figure:: diagrams/role-mixin-subkind.svg
      :align: center

      A «roleMixin» mediated by a relator subkind.

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «roleMixin» class can specialize classes decorated with any of:
«category», «mixin», «roleMixin», «historicalRoleMixin», «phaseMixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «roleMixin» class can be specialized by classes decorated with any of:
«role», «historicalRole», «roleMixin», «historicalRoleMixin».

«phaseMixin»
~~~~~~~~~~~~

A class stereotyped as «phaseMixin» is an that classifies entities contingently in virtue of intrinsic conditions.

PhaseMixins are always defined in partitions, whose members capture alternative intrinsic conditions for entities that may follow different identity principles. Examples include *Living Animal* and *Deceased Animal*, which form a life-status partition of *Animal*; *Functional Device* and *Broken Device*, which form an operational-status partition of *Device*; and *Available Resource* and *Unavailable Resource*, which form an availability-status partition of *Resource*.

.. container:: figure-pair

   .. figure:: diagrams/phase-mixin.svg
      :align: center

      Example of a class categorized as «phaseMixin».

   .. figure:: diagrams/phase-mixin-device.svg
      :align: center

      A «phaseMixin» partition of devices.

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «phaseMixin» class can specialize classes decorated with any of:
«category», «mixin», «phaseMixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «phaseMixin» class can be specialized by classes decorated with any of:
«phase», «phaseMixin».

«mixin»
~~~~~~~

A class stereotyped as «mixin» is a that is semi-rigid.

Mixins capture properties that are essential to some of their instances and accidental to others. For example, *Musical Artist* may classify bands essentially, while classifying persons contingently when they are musicians; and *Legal Instrument* may classify contracts essentially, while classifying letters, declarations, or records contingently when they acquire legal force in a given institutional context.

.. figure:: diagrams/mixin.svg
   :align: center

   Example of a class categorized as «mixin».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «mixin» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «mixin» class can be specialized by classes decorated with any of:
«kind», «collective», «quantity», «relator», «intrinsicMode», «extrinsicMode», «quality», «abstract», «event», «situation», «type», «subkind», «role», «historicalRole», «phase», «category», «mixin», «roleMixin», «historicalRoleMixin», «phaseMixin».

Constraints
^^^^^^^^^^^

A «mixin» class cannot specialize a class decorated with an AntiRigidSortal or AntiRigidNonSortal stereotype.

.. code-block:: text

   context mixin
   inv mixinCantSpecializeAntiRigid:
       not self.general->exists(g |
           g.oclIsKindOf(AntiRigidSortal)
           or g.oclIsKindOf(AntiRigidNonSortal)
       )

A «mixin» class must include ontological natures of endurant types (e.g., ``OntologicalNature::FUNCTIONAL_COMPLEX`` or ``OntologicalNature::RELATOR``).

.. code-block:: text

   context mixin
   inv mixinHasToIncludeEndurantNatures:
       self.restrictedTo->exists(n |
           n = OntologicalNature::FUNCTIONAL_COMPLEX
           or n = OntologicalNature::COLLECTIVE
           or n = OntologicalNature::QUANTITY
           or n = OntologicalNature::RELATOR
           or n = OntologicalNature::INTRINSIC_MODE
           or n = OntologicalNature::EXTRINSIC_MODE
           or n = OntologicalNature::QUALITY
           or n = OntologicalNature::TYPE
       )

Association Stereotypes
-----------------------

.. figure:: diagrams/profile/endurant-associations.svg
   :align: center

   Fragment of the OntoUML Profile that defines association stereotypes for modeling endurants.


ExistentialDependence
~~~~~~~~~~~~~~~~~~~~~

An association whose instances are links between a dependent entity and an entity on which it depends. An entity *x* depends existentially on *y* if and only if, as a matter of necessity, *y* must exist whenever *x* exists.

Examples include a *Marriage* existentially depending on the spouses it unites, a *Headache* existentially depending on the person in whom it inheres, and a *Trust* existentially depending on the trusted entity.

.. figure:: diagrams/existential-dependence.svg
   :align: center

   Characterization, external dependence, and mediation.

Parthood
~~~~~~~~

An association whose instances hold between a part and a whole and that satisfy irreflexivity, asymmetry, and weak supplementation.

See a more detailed explanation of parthood below.

Examples include an *Engine* as a part of a *Car*, a *Tree* as a part of a *Forest*, an *English-Speaking Segment* as a part of a *Group of Visitors*, and a *Wine Portion* as a part of a larger *Wine Portion*.

.. figure:: diagrams/parthood.svg
   :align: center

   The four part-whole stereotypes.

«material»
~~~~~~~~~~

An association stereotyped as «material» is one whose instances connect two or more entities in virtue of an extrinsic aspect (a relator or an externally dependent).

Examples include *rents*, *isFriendOf*, *trusts*, and *loves*.

.. figure:: diagrams/material.svg
   :align: center

   Examples of associations categorized as «material».

Allowed Ends
^^^^^^^^^^^^

The type of every end of a «material» association must be a class that can only be instantiated by endurants, i.e., each end's ``restrictedTo`` is either a non-empty subset of the endurant natures.

Derivation Pattern
^^^^^^^^^^^^^^^^^^

A «material» association must be derived from the modeled truthmaker that grounds the relation.

For a multi-sided material relation, this truthmaker is typically a «relator» class connected to the relata by «mediation» associations. For example, the «material» *rents* association can be derived from the «relator» class *Rental Agreement*, which mediates the renter and the rented object.

For a one-sided material relation, this truthmaker is typically an extrinsic mode class connected to one relatum by «characterization» and to the other by «externalDependence». For example, the «material» *trusts* association can be derived from the externally dependent «extrinsicMode» class *Trust*, which inheres in the trusting agent and externally depends on the trusted entity.

«characterization»
~~~~~~~~~~~~~~~~~~

An association stereotyped as «characterization» is an existential dependence whose instances connect a mode or quality to the endurant in which it inheres as its bearer (and thus existentially depends on it).

The instances of a characterization are inherence relations, i.e., non-reflexive, asymmetric, anti-transitive, and functional existential dependence relations.

Examples include *Weight* characterizing *Person*, *Color* characterizing *Car*, *Headache* characterizing *Person*, and *Commitment* characterizing *Agent*.

.. figure:: diagrams/characterization.svg
   :align: center

   Examples of associations categorized as «characterization».

Allowed Ends
^^^^^^^^^^^^

- **Characterising End:** The type of the characterising end of a «characterisation» must be a class that can only be instantiated by modes or qualities, i.e. a class whose ``restrictedTo`` is a non-empty subset of ``INTRINSIC_MODE, EXTRINSIC_MODE, QUALITY``.

- **Bearer End:** The type of the bearer end of a «characterisation» must be a class that can only be instantiated by concrete individuals, i.e. a class whose ``restrictedTo`` is a non-empty subset of the concrete individual natures.

«mediation»
~~~~~~~~~~~

An association stereotyped as «mediation» is an existential dependence whose instances connect a relator to an endurant on which the relator existentially depends.

The instances of a mediation are non-functional inherence relations, i.e., non-reflexive, asymmetric, anti-transitive, and existential dependence relations.

Examples include the association between *Employment* and *Employee*, and between *Employment* and *Employer*, as well as the association between *Marriage* and *Spouse*.

.. figure:: diagrams/relator-roles.svg
   :align: center

   Examples of associations categorized as «mediation».

Allowed Ends
^^^^^^^^^^^^

- **Relator End:** The type of the relator end of a «mediation» must be a class that can only be instantiated by relators, i.e. a class whose ``restrictedTo`` is exactly RELATOR — whether derived (a «relator» class or a sortal specializing one) or set explicitly (a non-sortal so restricted).

- **Mediated End:** The type of the mediated end of a «mediation» must be a class that can only be instantiated by endurants, i.e. a class whose ``restrictedTo`` is a non-empty subset of the endurant natures.

«externalDependence»
~~~~~~~~~~~~~~~~~~~~

An association stereotyped as «externalDependence» is an existential dependence whose instances connect an extrinsic mode to an endurant on which it externally depends, i.e., an endurant that is mereologically disjoint from the bearer of this relation.

Examples include *Trust* externally depending on the trusted entity, *Love* externally depending on the loved entity, *Commitment* externally depending on the entity to which the commitment is directed, and *Admiration* externally depending on the admired entity.

.. figure:: diagrams/external-dependence.svg
   :align: center

   Examples of associations categorized as «externalDependence».

Allowed Ends
^^^^^^^^^^^^

- **Dependent End:** The type of the dependent end of an «externalDependence» must be a class that can only be instantiated by modes, i.e. a class whose ``restrictedTo`` is exactly ``EXTRINSIC_MODE``.

- **Dependee End:** The type of the dependee end of an «externalDependence» must be a class that can only be instantiated by concrete individuals, i.e. a class whose ``restrictedTo`` is a non-empty subset of the concrete individual natures.

«comparative»
~~~~~~~~~~~~~

An association stereotyped as «comparative» is one whose instances hold between entities compared in terms of their qualities.

Examples include *heavierThan*, compared in terms of their *Weight* qualities; *tallerThan*, compared in terms of their *Height* qualities; *olderThan*, compared in terms of their age; and *moreValuableThan*, compared in terms of their value ascriptions.

.. figure:: diagrams/comparative.svg
   :align: center

   Examples of associations categorized as «comparative».

Allowed Ends
^^^^^^^^^^^^

The type of each end of a «comparative» must be a class whose instances are concrete individuals, i.e., each end's type's ``restrictedTo`` is a non-empty subset of the concrete individual nature set.

Derivation Pattern
^^^^^^^^^^^^^^^^^^

A «comparative» association must be derived from the intrinsic qualities of its relata that ground the comparison.

This truthmaker is a type of quality borne by each relatum, whose individual qualities are related by an internal, non-descriptive relation over their values. The «comparative» association is connected by dependency to that quality type, and a derivation rule expresses the comparison as a condition relating the values of the qualities that inhere in the relata. For example, the «comparative» *heavierThan* association can be derived from the *Weight* quality borne by each *Person*, holding between two persons whenever the weight value of the first is greater than that of the second.

The relation holding between the qualities need not be an ordering; any internal, non-descriptive relation may serve. For example, the «comparative» *sameAgeAs* association can be derived from the *Age* quality borne by each relatum, holding whenever the two age values coincide.

«componenthood»
~~~~~~~~~~~~~~~

An association stereotyped as «componenthood» is a parthood whose instances connect two objects, a part and a whole, the part playing a functional role with respect to the whole.

In addition to the formal properties defined for parthood, componenthood associations are also non-transitive, i.e., transitive in some cases and anti-transitive in others.

Examples include *Engine* as a component of *Car*, *Heart* as a component of *Circulatory System*, *Keyboard* as a component of *Computer*, and sortalMustSpecializeUltimateSortal*Department* as a component of *Organization*.

.. figure:: diagrams/componenthood.svg
   :align: center

   Examples of associations categorized as «componenthood».

Allowed Ends
^^^^^^^^^^^^

- **Component End:** The type of the component end of a «componenthood» must be a class that can only be instantiated by functional complexes, i.e. a class whose ``restrictedTo`` is exactly ``FUNCTIONAL_COMPLEX``.

- **Whole End:** The type of the whole end of a «componenthood» must be a class that can only be instantiated by functional complexes, i.e. a class whose ``restrictedTo`` is exactly ``FUNCTIONAL_COMPLEX``.

«membership»
~~~~~~~~~~~~

An association stereotyped as «membership» is a parthood association whose instances connect two objects, a part and whole, the part playing a uniform role with respect to the whole, indistinguishable from that of every other part.

In addition to the formal properties defined for parthood, membership associations are also anti-transitive.

Examples include *Tree* as a member of *Forest*, *Card* as a member of *Deck of Cards*, *Lion* as a member of *Pack*, and *Visitor* as a member of *Group of Visitors*.

.. figure:: diagrams/membership.svg
   :align: center

   Examples of associations categorized as «membership».

Allowed Ends
^^^^^^^^^^^^

- **Member End:** The type of the member end of a «membership» must be a class that can only be instantiated by substantials, i.e. a class whose ``restrictedTo`` is a non-empty subset of the substantial nature set.

- **Collection End:** The type of the collection end of a «membership» must be a class that can only be instantiated by collectives, i.e. a class whose ``restrictedTo`` is exactly ``COLLECTIVE``.

«subCollection»
~~~~~~~~~~~~~~~

An association stereotyped as «subCollection» is a parthood that holds between two collectives, further structuring the whole.

In addition to the formal properties defined for parthood, membership associations are also transitive.

Examples include *English-Speaking Segment* as a subcollective of *Group of Visitors*, *Dutch-Speaking Segment* as a subcollective of *Group of Visitors*, *Northern Part of the Black Forest* as a subcollective of *Black Forest*, and *Underage Children of John* as a subcollective of *Children of John*.

Moreover, a member of a collective is also a member of any of its super-collectives, i.e., the collectives of which that collective is a part. For instance, if John is a member of the English-speaking segment of a group of visitors, then John is also a member of that group of visitors.

.. figure:: diagrams/subcollection.svg
   :align: center

   Examples of associations categorized as «subCollection».

Allowed Ends
^^^^^^^^^^^^

- **Subcollection End:** The type of the subcollection end of a «subCollection» must be a class that can only be instantiated by collectives, i.e. a class whose ``restrictedTo`` is exactly ``COLLECTIVE``.

- **Whole End:** The type of the whole end of a «subCollection» must be a class that can only be instantiated by collectives, i.e. a class whose ``restrictedTo`` is exactly ``COLLECTIVE``.

«subQuantity»
~~~~~~~~~~~~~

An association stereotyped as «subQuantity» is a parthood whose instances connect a quantity (the part) to a larger quantity (the whole).

In addition to the formal properties defined for parthood, subQuantity associations are also transitive.

Examples include a *Water Portion* as a subquantity of a *Wine Portion*, and a *Cement Portion* and a *Sand Portion* as subquantities of a *Concrete Batch*.

Quantities are maximal entities; therefore, they cannot have parts of the same quantity kind (e.g., a portion of wine cannot be composed of other portions of wine). So, every sub-quantity of a given quantity is a maximal individual of a different quantity kind (e.g., there is only one portion of alcohol that composes a portion of wine).

.. figure:: diagrams/subquantity.svg
   :align: center

   Examples of associations categorized as «subQuantity».

Allowed Ends
^^^^^^^^^^^^

- **Subquantity End:** The type of the subquantity end of a «subQuantity» must be a class that can only be instantiated by quantities, i.e. a class whose ``restrictedTo`` is exactly ``QUANTITY``.

- **Whole End:** The type of the whole end of a «subQuantity» must be a class that can only be instantiated by quantities, i.e. a class whose ``restrictedTo`` is exactly ``QUANTITY``.

«constitution»
~~~~~~~~~~~~~~

An association stereotyped as «constitution» is one whose instances connect a concrete individual to another concrete individual, of the same broad ontological category but of a different ultimate sortal, from which it derives its basic properties.

Constitution relations are irreflexive and asymmetric.

Examples include a *Lump of Clay* constituting a *Statue*, a *Group of Musicians* constituting a *Band*, the sum of the reciprocal *Commitments* and *Claims* between two spouses constituting their *Marriage*, and the act of *Raising One's Hand* constituting an act of *Voting*.

Constitution should not be confused with parthood: it does not satisfy weak supplementation and is, therefore, not a part-whole relation. Consider a *Statue* constituted by a single *Lump of Clay*. If constitution were a case of parthood, the lump would be a proper part of the statue, and weak supplementation would require the statue to have at least one further part disjoint from the lump. But no such part exists: the statue is only made out of clay. Constitution thus admits a “whole” with a single proper “part”, which no genuine part-whole relation allows.

Constitution should also not be confused with identity: although a constituent and the individual it constitutes spatiotemporally overlap, they obey different identity principles. For example, a lump of clay survives being reshaped, while the statue it constitutes does not; conversely, a statue survives the loss of a minor piece, in which case it simply becomes constituted by a different lump of clay. Likewise, a band may be constituted by different groups of musicians over time: replacing the drummer yields a different group, whose membership is fixed, but the same band.

.. figure:: diagrams/constitution.svg
   :align: center

   Examples of associations categorized as «constitution».

Allowed Ends
^^^^^^^^^^^^

- **Constituent End:** The type of the constituent end of a «constitution» must be a class that can only be instantiated by concrete individuals, i.e. a class whose ``restrictedTo`` is a non-empty subset of the concrete individual natures.

- **Constituted End:** The type of the constituted end of a «constitution» must be a class that can only be instantiated by concrete individuals, i.e. a class whose ``restrictedTo`` is a non-empty subset of the concrete individual natures.

Constraints
^^^^^^^^^^^

The types of the ends of a «constitution» association must admit ontological natures within the same broad category of concrete individuals: substantials are constituted by substantials, aspects by aspects, and events by events.

.. code-block:: text

   context constitution
   inv constitutionEndsOfSameCategory:
       let t1 : Type = self.memberEnd->at(1).type in
       let t2 : Type = self.memberEnd->at(2).type in
       self.memberEnd->size() = 2
       and t1.oclIsKindOf(OntoUMLClass)
       and t2.oclIsKindOf(OntoUMLClass)
       and t1.oclAsType(OntoUMLClass).restrictedTo->notEmpty()
       and t2.oclAsType(OntoUMLClass).restrictedTo->notEmpty()
       and
       (
           (
               t1.oclAsType(OntoUMLClass).restrictedTo->forAll(n |
                   n = OntologicalNature::FUNCTIONAL_COMPLEX
                   or n = OntologicalNature::COLLECTIVE
                   or n = OntologicalNature::QUANTITY
               )
               and t2.oclAsType(OntoUMLClass).restrictedTo->forAll(n |
                   n = OntologicalNature::FUNCTIONAL_COMPLEX
                   or n = OntologicalNature::COLLECTIVE
                   or n = OntologicalNature::QUANTITY
               )
           )
           or
           (
               t1.oclAsType(OntoUMLClass).restrictedTo->forAll(n |
                   n = OntologicalNature::RELATOR
                   or n = OntologicalNature::INTRINSIC_MODE
                   or n = OntologicalNature::EXTRINSIC_MODE
                   or n = OntologicalNature::QUALITY
               )
               and t2.oclAsType(OntoUMLClass).restrictedTo->forAll(n |
                   n = OntologicalNature::RELATOR
                   or n = OntologicalNature::INTRINSIC_MODE
                   or n = OntologicalNature::EXTRINSIC_MODE
                   or n = OntologicalNature::QUALITY
               )
           )
           or
           (
               t1.oclAsType(OntoUMLClass).restrictedTo->forAll(n |
                   n = OntologicalNature::EVENT
               )
               and t2.oclAsType(OntoUMLClass).restrictedTo->forAll(n |
                   n = OntologicalNature::EVENT
               )
           )
       )

The types of the ends of a «constitution» association cannot inherit their identity principle from the same ultimate sortal, since constituent and constituted must be of different kinds.

.. code-block:: text

   context constitution
   inv constitutionEndsOfDifferentKinds:
       let t1 : Type = self.memberEnd->at(1).type in
       let t2 : Type = self.memberEnd->at(2).type in
       self.memberEnd->size() = 2
       and t1.oclIsKindOf(Classifier)
       and t2.oclIsKindOf(Classifier)
       and
       (
           let a1 : Set(Classifier) =
               t1.oclAsType(Classifier).general->closure(c | c.general) in
           let a2 : Set(Classifier) =
               t2.oclAsType(Classifier).general->closure(c | c.general) in
           not (
               (t1.oclIsKindOf(UltimateSortal) and (t1 = t2 or a2->includes(t1)))
               or (t2.oclIsKindOf(UltimateSortal) and a1->includes(t2))
               or a1->exists(x | x.oclIsKindOf(UltimateSortal) and a2->includes(x))
           )
       )

Property Stereotypes
--------------------

.. figure:: diagrams/profile/endurant-properties.svg
   :align: center

   Fragment of the OntoUML Profile that defines property stereotypes for modeling endurants.


«addOnly»
~~~~~~~~~

A property stereotyped as «addOnly» is one whose values may be added at any time but, once added, may not be removed or altered for as long as the owning object exists.

Typical uses are properties that record history, such as the diagnoses received by a patient or the purchases made by a customer. For instance, if the association end ``purchases`` of ``Customer`` is stereotyped as «addOnly», new purchases may be linked to Maria at any time, but none of them can later be unlinked or substituted.

The stereotype is only meaningful for multivalued or optional properties; and it is incompatible with read-only properties, which admit no additions at all.

The stereotype restores the ``addOnly`` changeability of UML 1.x, which UML 2 dropped.

.. figure:: diagrams/add-only.svg
   :align: center

   A property that only accumulates links.

Constraints
^^^^^^^^^^^

A property decorated as «addOnly» must be multivalued or single-valued and optional ``[0..1]``.

.. code-block:: text

   context addOnly
   inv addOnlyMultiplicity:
       self.upper > 1
       or self.upper = *
       or (self.lower = 0 and self.upper = 1)

A property decorated as «addOnly» must not be read-only.

.. code-block:: text

   context addOnly
   inv addOnlyNotReadOnly:
       self.isReadOnly = false
